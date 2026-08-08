from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from Mercado.models import Mercado
from Mercado.form import MercadoForm, MercadoEditForm

#from django.http import HttpResponse

def home(request):
    return render(request, "Mercado/index.html")

def mostrar_activos(request):
    nombre = request.GET.get("nombre", "")
    list_mercado = Mercado.objects.all()
    if nombre is not None:
        list_mercado = Mercado.objects.filter( Q(nombre__icontains=nombre) |
            Q(ticker__icontains=nombre))
    contexto = {
        "list_mercado": list_mercado
    }

    return render (request, "Mercado/list_mercado.html", contexto)

def ver_activo(request, code):
    activo = get_object_or_404(Mercado,code=code)
    contexto = {
        "activo" : activo
    }
    return render(request, "Mercado/ver_activo.html", contexto)

# CRUD

def crear_activo(request):
    if request.method == "POST":
        form = MercadoForm(request.POST) # Trae todo lo que ingresa el usuario
        if form.is_valid():
            form.save()
            return redirect("list_mercado")
    else:
        form = MercadoForm()

    return render(request, "Mercado/crear_activo.html",{"form":form})        


def editar_activo(request, code):
    activo = get_object_or_404(Mercado, code=code)
    if request.method == "POST":
        form = MercadoEditForm(request.POST, instance=activo)
        if form.is_valid():
            form.save()
            return redirect("ver_activo", code=code)
    else:
            form = MercadoEditForm(instance=activo)
    
    return render(request, "Mercado/editar_activo.html",{"form":form, "activo": activo})        
        
def consulta_eliminar_activo(request, code):
    return render (request, "Mercado/eliminar_activo.html", {"code": code})
    

def eliminar_activo(request, code):
    activo = get_object_or_404(Mercado, code=code)
    if request.method == "POST":
        activo.delete()
        return redirect("list_mercado")        


