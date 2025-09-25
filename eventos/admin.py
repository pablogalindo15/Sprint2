from django.contrib import admin
from .models import EventoEnvio
@admin.register(EventoEnvio)
class EventoEnvioAdmin(admin.ModelAdmin):
    list_display = ("guia","estado","fuente","creado_en")
    list_filter = ("estado","fuente")
    search_fields = ("guia__numero_guia",)
