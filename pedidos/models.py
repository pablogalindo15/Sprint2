from django.db import models

class Pedido(models.Model):
    ESTADOS = [
        ("creado", "Creado"),
        ("pagado", "Pagado"),
        ("alistado", "Alistado"),
        ("facturado", "Facturado"),
        ("cancelado", "Cancelado"),
    ]

    id_externo = models.CharField(max_length=64, unique=True, db_index=True)
    estado_pedido = models.CharField(max_length=16, choices=ESTADOS, default="creado")
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    moneda = models.CharField(max_length=8, default="COP")
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-creado_en"]

    def __str__(self):
        return f"Pedido {self.id_externo} ({self.estado_pedido})"
