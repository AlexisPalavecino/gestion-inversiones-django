from django.urls import path
from clientes.views import *


urlpatterns = [
    path("clientes/listar", ClientesListView.as_view(), name="list_clientes"),
    path("clientes/crear", ClientesCreateView.as_view(), name="crear_cliente"),
    path("editar/<str:code>", ClienteUpdateView.as_view(), name="update_clientes"),
    path("eliminar/<str:code>", ClienteDeleteView.as_view(), name="eliminar_cliente"),
    path("detalle/<str:code>", ClienteDetailView.as_view(), name="detalle_cliente"),
    
]