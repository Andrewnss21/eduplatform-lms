"""
Vistas basadas en ViewSets para la aplicación 'courses'.

Implementa operaciones CRUD completas (GET, POST, PUT, PATCH, DELETE)
para cursos, lecciones e inscripciones aplicando clases de permisos de DRF.
"""

from rest_framework import permissions, viewsets

from .models import Curso, Inscripcion, Leccion
from .serializers import CursoSerializer, InscripcionSerializer, LeccionSerializer


class CursoViewSet(viewsets.ModelViewSet):
    """
    ViewSet CRUD para los cursos de la plataforma.
    - Lectura pública (GET) para mostrar el catálogo de cursos.
    - Escritura (POST, PUT, PATCH, DELETE) restringida a usuarios autenticados con JWT.
    """

    queryset = Curso.objects.select_related('instructor').prefetch_related('lecciones').all()
    serializer_class = CursoSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        """Asigna al usuario autenticado como instructor si no se especificó otro en el JSON."""
        if 'instructor' in serializer.validated_data:
            serializer.save()
        else:
            serializer.save(instructor=self.request.user)


class LeccionViewSet(viewsets.ModelViewSet):
    """
    ViewSet CRUD para las lecciones de cada curso.
    Permite lectura pública y requiere autenticación para crear, editar o eliminar.
    """

    queryset = Leccion.objects.select_related('curso').all()
    serializer_class = LeccionSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class InscripcionViewSet(viewsets.ModelViewSet):
    """
    ViewSet CRUD para gestionar inscripciones de estudiantes en cursos.
    Todas las operaciones requieren autenticación mediante token JWT.
    """

    queryset = Inscripcion.objects.select_related('estudiante', 'curso').all()
    serializer_class = InscripcionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        """Asigna al usuario autenticado como estudiante si no se envió el campo explícitamente."""
        if 'estudiante' in serializer.validated_data:
            serializer.save()
        else:
            serializer.save(estudiante=self.request.user)
