from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin

from django.urls import reverse_lazy

from django.views.generic import (
    CreateView,
    DetailView,
    UpdateView
)


class RegistroView(CreateView):

    form_class = UserCreationForm

    template_name = "usuarios/registro.html"

    success_url = reverse_lazy("login")

class PerfilView(LoginRequiredMixin, DetailView):

    model = User

    template_name = "usuarios/perfil.html"

    context_object_name = "usuario"

    def get_object(self):
        return self.request.user

    
class EditarPerfilView(LoginRequiredMixin, UpdateView):

    model = User

    fields = ["username", "email", "first_name", "last_name"]

    template_name = "usuarios/editar_perfil.html"

    success_url = reverse_lazy("perfil")

    def get_object(self):
        return self.request.user
    
