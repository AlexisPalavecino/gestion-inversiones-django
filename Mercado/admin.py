from django.contrib import admin
from Mercado.models import Mercado

#admin.site.register(Mercado)
# Register your models here.
@admin.register(Mercado)
class MercadoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "ticker", )

    list_display_links = ("nombre",)

    search_fields = ("ticker", "nombre")

    list_filter = ("nombre",)

    ordering = ("nombre", "ticker")

    readonly_fields = ("fecha_de_alta",)