from django.contrib import admin
from .models import Sala, Reserva

@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'capacidad', 'activa', 'esta_disponible')
    list_filter = ('activa',)
    search_fields = ('nombre',)

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('sala', 'rut_usuario', 'fecha_inicio', 'fecha_termino')
    readonly_fields = ('fecha_inicio',) 