import json
from django.db import transaction
from django.http import HttpResponseBadRequest
from guias.models import GuiaEnvio
from transportadores.models import Transportador
from guias.logic.maquina_estados import aplicar_transicion

def actualizar_estado_desde_payload(numero_guia: str, raw_body: bytes):
    # 1) Parseo robusto del JSON
    try:
        data = json.loads(raw_body.decode("utf-8"))
    except Exception:
        return None, HttpResponseBadRequest("JSON inválido")

    # 2) Campos obligatorios y normalización
    siguiente = data.get("estado")
    if not siguiente:
        return None, HttpResponseBadRequest("Falta 'estado'")
    if isinstance(siguiente, str):
        siguiente = siguiente.strip().lower()

    nota = (data.get("nota") or "").strip()
    t_code = (data.get("transportador_codigo") or "").strip() or None

    lat = data.get("lat")
    lng = data.get("lng")
    try:
        lat = float(lat) if lat is not None else None
        lng = float(lng) if lng is not None else None
    except (TypeError, ValueError):
        return None, HttpResponseBadRequest("Coordenadas inválidas: 'lat' y 'lng' deben ser numéricos")

    # 3) Validación de estado permitido por catálogo (3 estados del ASR)
    estados_validos = {k for k, _ in GuiaEnvio.ESTADOS}
    if siguiente not in estados_validos:
        return None, HttpResponseBadRequest(
            f"Estado inválido: '{siguiente}'. Válidos: {', '.join(sorted(estados_validos))}"
        )

    # 4) Transacción corta con bloqueo por fila para consistencia
    with transaction.atomic():
        guia = (
            GuiaEnvio.objects
            .select_for_update()
            .select_related("transportador", "pedido")
            .get(numero_guia=numero_guia)
        )

        # (opcional) normalizar legacy si alguna guía quedó con estados antiguos
        if guia.estado_envio not in estados_validos:
            guia.estado_envio = "recibido"
            guia.save(update_fields=["estado_envio", "actualizado_en"])

        # Transportador (si se envía, debe existir y estar activo)
        por = None
        if t_code:
            por = Transportador.objects.filter(codigo=t_code, activo=True).first()
            if por is None:
                return None, HttpResponseBadRequest(f"Transportador '{t_code}' no existe o no está activo")

        estado_anterior = guia.estado_envio
        try:
            aplicar_transicion(
                guia,
                siguiente,
                nota=nota,
                por_transportador=por,
                lat=lat,
                lng=lng,
            )
        except ValueError as e:
            # Transición no permitida por la máquina de estados → 400
            return None, HttpResponseBadRequest(str(e))

    # 5) Respuesta JSON serializable (estado ya persistido)
    return {
        "numero_guia": guia.numero_guia,
        "estado_anterior": estado_anterior,
        "estado": guia.estado_envio,
        "pedido": guia.pedido.id_externo,
        "transportador": guia.transportador.codigo,
        "actualizado_en": guia.actualizado_en.isoformat(),
    }, None
