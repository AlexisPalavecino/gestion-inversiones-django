from django.urls import path
from Mercado.views import *

urlpatterns = [
    path("", home, name="home"),
    path("Mercado/", mostrar_activos, name ="list_mercado"),
    path("ver_activo/<str:code>", ver_activo, name ="ver_activo"),
    path("crear_activo/", crear_activo, name ="crear_activo"),
    path("Mercado/actualizar/<str:code>", editar_activo, name ="editar_activo"),
    path("Mercado/eliminar/<str:code>", eliminar_activo, name ="eliminar_activo"),
    path("Mercado/consulta-eliminar/<str:code>", consulta_eliminar_activo, name ="consulta_eliminar_activo"),
]