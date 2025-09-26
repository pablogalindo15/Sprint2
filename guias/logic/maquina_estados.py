from django.utils import timezone

# === TRANSICIONES (ASR) ===
_ALLOWED = {
    "recibido": {"en_transito"},
    "recibido": {"recibido"},
    "recibido": {"entregado"},
    "en_transito": {"entregado"},
    "en_transito": {"en_transito"},
    "en_transito": {"recibido"},
    "entregado": {"entregado"},
    "entregado": {"recibido"},
    "entregado": {"en_transito"},
    "entregado": set(),
}

def puede_transicionar(actual: str, siguiente: str) -> bool:
    return siguiente in _ALLOWED.get(actual, set())

def aplicar_transicion(guia, siguiente: str, *, nota="", por_transportador=None, lat=None, lng=None):
    if not puede_transicionar(guia.estado_envio, siguiente):
        raise ValueError(f"Transición inválida: {guia.estado_envio} → {siguiente}")

    ahora = timezone.now()
    guia.estado_envio = siguiente
    guia.ultima_actualizacion = ahora
    if siguiente == "entregado":
        guia.entrega_en = ahora
    guia.save(update_fields=["estado_envio", "ultima_actualizacion", "entrega_en", "actualizado_en"])

    # import tardío para evitar ciclos
    from eventos.models import EventoEnvio
    EventoEnvio.objects.create(
        guia=guia,
        estado=siguiente,
        nota=nota or "",
        fuente="app_transportador" if por_transportador else "sistema",
        transportador=por_transportador,
        latitud=lat,
        longitud=lng,
    )
