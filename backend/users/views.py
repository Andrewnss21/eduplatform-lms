"""
Vistas basadas en ViewSets para la aplicación 'users'.

Exponen endpoints CRUD completos (GET, POST, PUT, PATCH, DELETE) protegidos
con autenticación JWT mediante el permiso IsAuthenticated.
"""

from django.contrib.auth.models import User
from rest_framework import permissions, viewsets

from .models import PerfilUsuario
from .serializers import PerfilUsuarioSerializer, UsuarioSerializer


class UsuarioViewSet(viewsets.ModelViewSet):
    """
    ViewSet CRUD para gestionar cuentas de usuario (estudiantes e instructores).
    Requiere un token JWT válido para cualquier operación de lectura o escritura.
    """

    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]


class PerfilUsuarioViewSet(viewsets.ModelViewSet):
    """
    ViewSet CRUD para gestionar los perfiles académicos de los usuarios del LMS.
    Solo usuarios autenticados pueden consultar o modificar perfiles.
    """

    queryset = PerfilUsuario.objects.select_related('usuario').all()
    serializer_class = PerfilUsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]
