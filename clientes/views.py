# Create your views here.
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    DeleteView,
    CreateView,
    UpdateView
)
from clientes.models import Clientes


class ClientesListView(ListView):
    model = Clientes
    template_name = "clientes/list_clientes.html"
    context_object_name = "list_clientes"
    
    def get_queryset(self):
        lista_clientes = super().get_queryset() # QuerySetClientes
        nombre = self.request.GET.get("nombre")
        
        if nombre is not None:
            lista_clientes = lista_clientes.filter(nombre__icontains=nombre)
        return lista_clientes

class ClientesCreateView(CreateView):
    model = Clientes
    fields = ["nombre", "apellido", "dni", "cuit","telefono"]
    template_name = "clientes/crear_cliente.html"
    
    def get_success_url(self):
        return reverse_lazy(
            "detalle_cliente",
            kwargs={"code": self.object.code}
        )

class ClienteDetailView(DetailView):
    model = Clientes
    template_name = "clientes/detalle_cliente.html"
    context_object_name = "cliente"
    slug_field = "code"
    slug_url_kwarg = "code"
    

class ClienteUpdateView(UpdateView):
    model = Clientes
    fields = ("nombre", "apellido", "dni","cuit", "telefono")
    template_name = "clientes/clientes_form.html"
    slug_field = "code"
    slug_url_kwarg = "code"
    
    def get_success_url(self):
        return reverse_lazy(
            "detalle_cliente",
            kwargs={"code": self.object.code}
        )

class ClienteDeleteView(DeleteView):
    model = Clientes
    template_name = "clientes/cliente_consultar_eliminar.html"
    slug_field = "code"
    slug_url_kwarg = "code"
    success_url = reverse_lazy("list_clientes")