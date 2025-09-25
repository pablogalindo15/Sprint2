from django.contrib import admin
from .models import Pedido
@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ("id_externo","estado_pedido","total","moneda","creado_en")
    search_fields = ("id_externo",)
