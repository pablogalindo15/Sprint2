from django.urls import path
from . import views

app_name = "guias"

urlpatterns = [
    path("guias/", views.lista_guias, name="lista"),
    path("guias/<str:numero>/", views.detalle_guia, name="detalle"),
    path("api/guias/<str:numero>/estado/", views.actualizar_estado_guia, name="api_actualizar_estado"),
]
