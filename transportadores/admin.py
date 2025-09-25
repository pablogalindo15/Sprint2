from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Transportador
@admin.register(Transportador)
class TransportadorAdmin(admin.ModelAdmin):
    list_display = ("codigo","nombre","activo")
    search_fields = ("codigo","nombre")
