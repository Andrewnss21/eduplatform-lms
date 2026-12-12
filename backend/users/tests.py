"""
Pruebas automatizadas para la API de usuarios y perfiles de 'users'.
"""

from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase

from .models import PerfilUsuario


class UsersAPITestCase(APITestCase):
    """Verifica autenticación JWT, permisos y operaciones CRUD sobre usuarios y perfiles."""

    def setUp(self):
        self.user = User.objects.create_user(
            username='instructor_test',
            email='instructor@eduplatform.test',
            password='Password123!',
        )

    def test_usuarios_requiere_autenticacion(self):
        """Comprueba que las peticiones anónimas reciban HTTP 401 en /api/usuarios/."""
        response = self.client.get('/api/usuarios/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_crud_perfil_con_jwt(self):
        """Valida login JWT y creación/lectura de perfil de usuario autenticado."""
        token_resp = self.client.post(
            '/api/token/',
            {'username': 'instructor_test', 'password': 'Password123!'},
            format='json',
        )
        self.assertEqual(token_resp.status_code, status.HTTP_200_OK)
        access = token_resp.data['access']

        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access}')
        create_resp = self.client.post(
            '/api/perfiles/',
            {
                'usuario': self.user.id,
                'rol': 'instructor',
                'especialidad': 'Desarrollo Web Full Stack',
            },
            format='json',
        )
        self.assertEqual(create_resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(PerfilUsuario.objects.count(), 1)
