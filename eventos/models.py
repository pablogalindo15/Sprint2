from django.db import models
from guias.models import GuiaEnvio
from transportadores.models import Transportador

class EventoEnvio(models.Model):
    FUENTES = [
        ("app_transportador", "App transportador"),
        ("operador", "Operador"),
        ("sistema", "Sistema"),
    ]

    guia = models.ForeignKey(GuiaEnvio, on_delete=models.CASCADE, related_name="eventos")

    # === choices enlazados a GuiaEnvio.ESTADOS (3 estados) ===
    estado = models.CharField(max_length=32, choices=GuiaEnvio.ESTADOS)

    nota = models.TextField(blank=True, null=True)
    fuente = models.CharField(max_length=32, choices=FUENTES, default="sistema")
    transportador = models.ForeignKey(Transportador, on_delete=models.SET_NULL, null=True, blank=True)
    latitud = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitud = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado_en"]
        indexes = [models.Index(fields=["guia", "creado_en"])]

    def __str__(self):
        return f"{self.guia.numero_guia} → {self.estado} @ {self.creado_en:%Y-%m-%d %H:%M:%S}"
