"""
Configuración de la aplicación 'courses' dentro del proyecto Django.
"""

from django.apps import AppConfig


class CoursesConfig(AppConfig):
    """Define los metadatos y el campo autoincremental por defecto para la app de cursos."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'courses'
    verbose_name = 'Gestión de Cursos, Lecciones e Inscripciones'
