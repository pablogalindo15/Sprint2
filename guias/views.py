import time
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, Http404
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from .models import GuiaEnvio
from .services.services_guias import actualizar_estado_desde_payload

def lista_guias(request):
    estado = request.GET.get("estado")
    qs = GuiaEnvio.objects.select_related("pedido","transportador")
    if estado:
        qs = qs.filter(estado_envio=estado)
    return render(request, "sprint2/guias/lista.html", {"guias": qs[:200], "estado": estado})

def detalle_guia(request, numero):
    g = get_object_or_404(GuiaEnvio.objects.select_related("pedido","transportador"), numero_guia=numero)
    return render(request, "sprint2/guias/detalle.html", {"g": g})

@csrf_exempt
@require_http_methods(["PATCH","POST"])
def actualizar_estado_guia(request, numero):
    t0 = time.time()
    try:
        data, error = actualizar_estado_desde_payload(numero, request.body)
    except GuiaEnvio.DoesNotExist:
        raise Http404("Guía no encontrada")
    if error:
        return error
    resp = JsonResponse(data, status=200)
    resp["X-Processing-Time-ms"] = str(int((time.time() - t0) * 1000))
    return resp
