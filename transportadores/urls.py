from django.urls import path
from . import views

app_name = "transportadores"
urlpatterns = [
    path("transportadores/", views.lista_transportadores, name="lista"),
]
