from django.urls import path
from . import views

app_name = "pedidos"
urlpatterns = [
    path("pedidos/", views.lista_pedidos, name="lista"),
]
