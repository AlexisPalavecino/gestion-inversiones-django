from django.urls import path
from usuarios.views import (
    RegistroView,
    PerfilView,
    EditarPerfilView,
)

urlpatterns = [

    path("registro/", RegistroView.as_view(), name="registro"),

    path("perfil/", PerfilView.as_view(), name="perfil"),

    path("perfil/editar/", EditarPerfilView.as_view(), name="editar_perfil"),

]