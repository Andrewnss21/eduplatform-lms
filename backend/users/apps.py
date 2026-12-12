"""
Configuración de la aplicación 'users' dentro del proyecto Django.
"""

from django.apps import AppConfig


class UsersConfig(AppConfig):
    """Define los metadatos y la clave primaria por defecto para la app de usuarios."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'
    verbose_name = 'Gestión de Usuarios y Perfiles LMS'
