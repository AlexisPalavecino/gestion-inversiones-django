from django import forms
from Mercado.models import Mercado

class MercadoForm(forms.ModelForm):
    class Meta:
        model = Mercado
        fields = ("nombre", "ticker", "Codigo_cnv", "ISIN","activo","Tipo_Mercado")
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "ticker": forms.TextInput(attrs={"class": "form-control"}),
            "Codigo_cnv": forms.NumberInput(attrs={"class": "form-control"}),
            "ISIN": forms.TextInput(attrs={"class": "form-control"}),
            "Tipo_Mercado": forms.Select(attrs={"class": "form-control"}),
            "activo": forms.Select(attrs={"class":"form-select"}),
        }

class MercadoEditForm(forms.ModelForm):
    class Meta:
        model = Mercado
        fields = ("nombre", "ticker","activo","Tipo_Mercado")
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "ticker": forms.TextInput(attrs={"class": "form-control"}),
            "Tipo_Mercado": forms.Select(attrs={"class": "form-control"}),
            "activo": forms.Select(attrs={"class":"form-select"}),
        }