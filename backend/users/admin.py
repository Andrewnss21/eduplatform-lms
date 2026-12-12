"""
Registro de modelos de la aplicación 'users' en el panel administrativo de Django.
"""

from django.contrib import admin

from .models import PerfilUsuario


@admin.register(PerfilUsuario)
class PerfilUsuarioAdmin(admin.ModelAdmin):
    """Configuración de columnas, filtros y búsqueda para PerfilUsuario."""

    list_display = ('usuario', 'rol', 'especialidad', 'creado_en')
    list_filter = ('rol',)
    search_fields = ('usuario__username', 'usuario__email', 'especialidad')
