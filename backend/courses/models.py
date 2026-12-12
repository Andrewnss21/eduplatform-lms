"""
Modelos relacionales de la aplicación 'courses' para el LMS.

Incluye las entidades principales de negocio educativo:
- Curso: ofertado por un instructor.
- Leccion: unidad temática perteneciente a un curso.
- Inscripcion: vínculo único entre un estudiante y un curso.
"""

from django.contrib.auth.models import User
from django.db import models


class Curso(models.Model):
    """
    Representa un curso o taller corto dentro de la plataforma educativa.
    """

    # Niveles académicos disponibles para clasificar cada curso
    NIVEL_OPCIONES = (
        ('basico', 'Básico'),
        ('intermedio', 'Intermedio'),
        ('avanzado', 'Avanzado'),
    )

    # Título descriptivo del curso
    titulo = models.CharField(
        max_length=200,
        verbose_name='Título del curso',
    )
    # Resumen detallado de objetivos y contenido del curso
    descripcion = models.TextField(
        verbose_name='Descripción',
    )
    # Relación muchos a uno con el usuario instructor responsable del curso
    instructor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='cursos_dictados',
        verbose_name='Instructor',
    )
    # Nivel de dificultad del curso
    nivel = models.CharField(
        max_length=20,
        choices=NIVEL_OPCIONES,
        default='basico',
        verbose_name='Nivel',
    )
    # Duración estimada total en horas académicas
    duracion_horas = models.PositiveIntegerField(
        default=1,
        verbose_name='Duración (horas)',
    )
    # Bandera para controlar la visibilidad pública del curso
    publicado = models.BooleanField(
        default=True,
        verbose_name='Publicado',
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
        verbose_name = 'Curso'
        verbose_name_plural = 'Cursos'
        ordering = ['-creado_en']

    def __str__(self):
        return f'{self.titulo} ({self.get_nivel_display()})'


class Leccion(models.Model):
    """
    Representa una lección o módulo específico perteneciente a un curso.
    """

    # Clave foránea hacia el curso padre (si se elimina el curso, se eliminan sus lecciones)
    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE,
        related_name='lecciones',
        verbose_name='Curso',
    )
    # Título de la lección
    titulo = models.CharField(
        max_length=200,
        verbose_name='Título de la lección',
    )
    # Contenido teórico o guía de la lección
    contenido = models.TextField(
        verbose_name='Contenido',
    )
    # Posición secuencial de la lección dentro del temario del curso
    orden = models.PositiveIntegerField(
        default=1,
        verbose_name='Orden',
    )
    # Duración estimada de la lección en minutos
    duracion_minutos = models.PositiveIntegerField(
        default=15,
        verbose_name='Duración (minutos)',
    )
    # Campo de auditoría de creación
    creado_en = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Creado en',
    )

    class Meta:
        verbose_name = 'Lección'
        verbose_name_plural = 'Lecciones'
        ordering = ['orden', 'id']

    def __str__(self):
        return f'{self.curso.titulo} - {self.orden}. {self.titulo}'


class Inscripcion(models.Model):
    """
    Representa la matrícula o inscripción de un estudiante en un curso específico.
    """

    # Estados posibles del ciclo de vida de la inscripción
    ESTADO_OPCIONES = (
        ('activa', 'Activa'),
        ('completada', 'Completada'),
        ('cancelada', 'Cancelada'),
    )

    # Relación con el usuario estudiante inscrito
    estudiante = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='inscripciones',
        verbose_name='Estudiante',
    )
    # Relación con el curso en el cual se matricula el estudiante
    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE,
        related_name='inscripciones',
        verbose_name='Curso',
    )
    # Estado actual de la matrícula
    estado = models.CharField(
        max_length=20,
        choices=ESTADO_OPCIONES,
        default='activa',
        verbose_name='Estado',
    )
    # Porcentaje de avance del estudiante en el curso (0 a 100)
    progreso = models.PositiveIntegerField(
        default=0,
        verbose_name='Progreso (%)',
    )
    # Campo de auditoría que registra cuándo se realizó la inscripción
    creado_en = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Creado en',
    )

    class Meta:
        verbose_name = 'Inscripción'
        verbose_name_plural = 'Inscripciones'
        ordering = ['-creado_en']
        # Evita que un mismo estudiante se inscriba más de una vez en el mismo curso
        constraints = [
            models.UniqueConstraint(
                fields=['estudiante', 'curso'],
                name='unique_estudiante_curso',
            )
        ]

    def __str__(self):
        return f'{self.estudiante.username} -> {self.curso.titulo} ({self.estado})'
