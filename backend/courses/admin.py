"""
Registro de los modelos de 'courses' en el panel administrativo de Django.
"""

from django.contrib import admin

from .models import Curso, Inscripcion, Leccion


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    """Vista administrativa para la gestión de cursos."""

    list_display = ('titulo', 'instructor', 'nivel', 'duracion_horas', 'publicado', 'creado_en')
    list_filter = ('nivel', 'publicado')
    search_fields = ('titulo', 'descripcion', 'instructor__username')


@admin.register(Leccion)
class LeccionAdmin(admin.ModelAdmin):
    """Vista administrativa para la gestión de lecciones."""

    list_display = ('titulo', 'curso', 'orden', 'duracion_minutos', 'creado_en')
    list_filter = ('curso',)
    search_fields = ('titulo', 'curso__titulo')


@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    """Vista administrativa para el seguimiento de inscripciones."""

    list_display = ('estudiante', 'curso', 'estado', 'progreso', 'creado_en')
    list_filter = ('estado',)
    search_fields = ('estudiante__username', 'curso__titulo')
