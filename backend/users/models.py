"""
Modelos relacionales de la aplicación 'users' para el LMS.

Define el perfil extendido de usuario (estudiante o instructor) vinculado
mediante clave única (OneToOne) al modelo de usuario estándar de Django,
respetando la tabla previa de 'accounts' sin generar conflictos.
"""

from django.contrib.auth.models import User
from django.db import models


class PerfilUsuario(models.Model):
    """
    Representa el perfil académico de un usuario dentro de la plataforma LMS.
    Permite distinguir entre estudiantes e instructores y registrar su auditoría.
    """

    # Opciones de rol válidas dentro del flujo educativo del LMS
    ROL_OPCIONES = (
        ('estudiante', 'Estudiante'),
        ('instructor', 'Instructor'),
    )

    # Relación uno a uno con el usuario autenticado de Django
    usuario = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='perfil_usuario',
        verbose_name='Usuario',
    )
    # Rol desempeñado por el usuario en los cursos del LMS
    rol = models.CharField(
        max_length=20,
        choices=ROL_OPCIONES,
        default='estudiante',
        verbose_name='Rol en el LMS',
    )
    # Descripción o presentación personal del estudiante/instructor
    biografia = models.TextField(
        blank=True,
        verbose_name='Biografía',
    )
    # Área de especialidad o interés académico
    especialidad = models.CharField(
        max_length=120,
        blank=True,
        verbose_name='Especialidad',
    )
    # Campos de auditoría temporal automáticos
    creado_en = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Creado en',
    )
    actualizado_en = models.DateTimeField(
        auto_now=True,
        verbose_name='Actualizado en',
    )

    class Meta:
        verbose_name = 'Perfil de Usuario'
        verbose_name_plural = 'Perfiles de Usuario'
        ordering = ['-creado_en']

    def __str__(self):
        return f'{self.usuario.username} ({self.get_rol_display()})'
