from django.urls import path
from . import views

app_name = "eventos"
urlpatterns = [
    path("eventos/", views.lista_eventos, name="lista"),
]
