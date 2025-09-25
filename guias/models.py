from django.db import models
from pedidos.models import Pedido
from transportadores.models import Transportador

class GuiaEnvio(models.Model):

    ESTADOS = [
        ("recibido", "Recibido"),
        ("en_transito", "En tránsito"),
        ("entregado", "Entregado"),
    ]

    numero_guia = models.CharField(max_length=64, unique=True, db_index=True)
    pedido = models.ForeignKey(Pedido, on_delete=models.PROTECT, related_name="guias")
    transportador = models.ForeignKey(Transportador, on_delete=models.PROTECT, related_name="guias")

    estado_envio = models.CharField(max_length=32, choices=ESTADOS, default="recibido")
    ultima_actualizacion = models.DateTimeField(auto_now_add=True)
    entrega_en = models.DateTimeField(blank=True, null=True)

    # datos estándar guía
    destinatario = models.CharField(max_length=128)
    telefono = models.CharField(max_length=32, blank=True, null=True)
    direccion = models.CharField(max_length=255)
    ciudad = models.CharField(max_length=64)
    region = models.CharField(max_length=64, blank=True, null=True)
    pais = models.CharField(max_length=2, default="CO")
    postal = models.CharField(max_length=16, blank=True, null=True)
    peso_kg = models.DecimalField(max_digits=6, decimal_places=3, default=0)
    largo_cm = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    ancho_cm = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    alto_cm = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    valor_declarado = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    metodo_envio = models.CharField(max_length=32, default="estandar")
    notas = models.TextField(blank=True, null=True)

    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-creado_en"]
        indexes = [
            models.Index(fields=["estado_envio"]),
            models.Index(fields=["pedido", "transportador"]),
        ]

    def __str__(self):
        return f"{self.numero_guia} [{self.estado_envio}]"
