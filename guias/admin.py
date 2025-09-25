from django.contrib import admin
from .models import GuiaEnvio
@admin.register(GuiaEnvio)
class GuiaEnvioAdmin(admin.ModelAdmin):
    list_display = ("numero_guia","pedido","transportador","estado_envio","creado_en")
    search_fields = ("numero_guia","pedido__id_externo","transportador__codigo")
    list_filter = ("estado_envio","transportador")
