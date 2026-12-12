"""
Serializadores DRF para la aplicación 'courses'.

Convierte los modelos Curso, Leccion e Inscripcion a JSON y valida
las reglas de negocio antes de persistir cambios en la base de datos.
"""

from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Curso, Inscripcion, Leccion


class LeccionSerializer(serializers.ModelSerializer):
    """
    Serializador para las lecciones asociadas a cada curso.
    """

    # Nombre del curso padre en modo solo lectura para facilitar la visualización en el cliente
    curso_titulo = serializers.ReadOnlyField(source='curso.titulo')

    class Meta:
        model = Leccion
        fields = [
            'id',
            'curso',
            'curso_titulo',
            'titulo',
            'contenido',
            'orden',
            'duracion_minutos',
            'creado_en',
        ]
        read_only_fields = ['id', 'creado_en']

    def validate_orden(self, value):
        """Valida que el orden secuencial de la lección sea mayor o igual a 1."""
        if value < 1:
            raise serializers.ValidationError('El orden de la lección debe ser mayor o igual a 1.')
        return value

    def validate_duracion_minutos(self, value):
        """Valida que la duración en minutos sea positiva."""
        if value < 1:
            raise serializers.ValidationError('La duración debe ser de al menos 1 minuto.')
        return value


class CursoSerializer(serializers.ModelSerializer):
    """
    Serializador para la gestión CRUD de cursos del LMS.
    Permite asignar el instructor automáticamente desde el usuario autenticado si no se envía.
    """

    # El campo instructor es opcional en la petición POST; si se omite se asigna request.user
    instructor = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        required=False,
    )
    # Datos informativos de solo lectura para mostrar en la interfaz sin consultas adicionales
    instructor_nombre = serializers.ReadOnlyField(source='instructor.username')
    total_lecciones = serializers.IntegerField(source='lecciones.count', read_only=True)

    class Meta:
        model = Curso
        fields = [
            'id',
            'titulo',
            'descripcion',
            'instructor',
            'instructor_nombre',
            'nivel',
            'duracion_horas',
            'publicado',
            'total_lecciones',
            'creado_en',
            'actualizado_en',
        ]
        read_only_fields = ['id', 'creado_en', 'actualizado_en']

    def validate_titulo(self, value):
        """Asegura que el título del curso tenga una longitud mínima legible."""
        titulo_limpio = value.strip()
        if len(titulo_limpio) < 3:
            raise serializers.ValidationError('El título debe tener al menos 3 caracteres.')
        return titulo_limpio

    def validate_duracion_horas(self, value):
        """Valida que la duración total del curso sea mayor a cero."""
        if value < 1:
            raise serializers.ValidationError('La duración del curso debe ser al menos 1 hora.')
        return value


class InscripcionSerializer(serializers.ModelSerializer):
    """
    Serializador para las inscripciones de estudiantes en cursos.
    """

    # Si no se especifica estudiante en el payload, se asigna el usuario autenticado
    estudiante = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        required=False,
    )
    estudiante_nombre = serializers.ReadOnlyField(source='estudiante.username')
    curso_titulo = serializers.ReadOnlyField(source='curso.titulo')

    class Meta:
        model = Inscripcion
        fields = [
            'id',
            'estudiante',
            'estudiante_nombre',
            'curso',
            'curso_titulo',
            'estado',
            'progreso',
            'creado_en',
        ]
        read_only_fields = ['id', 'creado_en']

    def validate_progreso(self, value):
        """Garantiza que el porcentaje de progreso esté comprendido entre 0 y 100."""
        if value < 0 or value > 100:
            raise serializers.ValidationError('El progreso debe estar entre 0 y 100.')
        return value
