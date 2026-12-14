from django.contrib import admin

from .models import Comic, Editorial, Reserva


@admin.register(Editorial)
class EditorialAdmin(admin.ModelAdmin):
    search_fields = ['nombre']


@admin.register(Comic)
class ComicAdmin(admin.ModelAdmin):

    list_display = (
        'titulo',
        'editorial',
        'numero_tomo',
        'stock',
        'precio_clp',
        'tapa_dura',
        'disponible',
    )

    list_filter = (
        'editorial',
        'tapa_dura',
        'disponible',
    )

    search_fields = (
        'titulo',
    )

    @admin.display(description='Precio')
    def precio_clp(self, obj):
        return f"${obj.precio:,}".replace(',', '.')


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):

    list_display = (
        'codigo',
        'comic',
        'usuario',
        'nombre',
        'rut',
        'cantidad',
        'fecha_reserva',
    )

    list_filter = (
        'comic',
    )

    search_fields = (
        'nombre',
        'rut',
        'usuario__username',
    )