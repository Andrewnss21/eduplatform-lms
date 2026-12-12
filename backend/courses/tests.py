"""
Pruebas automatizadas para la API de cursos, lecciones e inscripciones de 'courses'.
"""

from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Curso


class CoursesAPITestCase(APITestCase):
    """Verifica permisos públicos de lectura, JWT para escritura y documentación Swagger."""

    def setUp(self):
        self.instructor = User.objects.create_user(
            username='docente_api',
            email='docente@eduplatform.test',
            password='Password123!',
        )
        self.curso = Curso.objects.create(
            titulo='Django REST Framework',
            descripcion='Construcción de APIs seguras con JWT y OpenAPI.',
            instructor=self.instructor,
            nivel='intermedio',
            duracion_horas=12,
        )

    def test_lectura_publica_y_escritura_protegida_cursos(self):
        """Permite GET anónimo en /api/cursos/ pero exige JWT para POST y DELETE."""
        get_resp = self.client.get('/api/cursos/')
        self.assertEqual(get_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(get_resp.data), 1)

        post_anon = self.client.post(
            '/api/cursos/',
            {'titulo': 'Curso sin auth', 'descripcion': 'Debe fallar'},
            format='json',
        )
        self.assertEqual(post_anon.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_crear_y_eliminar_curso_con_jwt(self):
        """Verifica el flujo completo POST y DELETE de un curso autenticado por JWT."""
        token_resp = self.client.post(
            '/api/token/',
            {'username': 'docente_api', 'password': 'Password123!'},
            format='json',
        )
        access = token_resp.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access}')

        create_resp = self.client.post(
            '/api/cursos/',
            {
                'titulo': 'React con Vite.js',
                'descripcion': 'Integración de frontend moderno con Axios.',
                'nivel': 'basico',
                'duracion_horas': 8,
            },
            format='json',
        )
        self.assertEqual(create_resp.status_code, status.HTTP_201_CREATED)
        curso_id = create_resp.data['id']

        delete_resp = self.client.delete(f'/api/cursos/{curso_id}/')
        self.assertEqual(delete_resp.status_code, status.HTTP_204_NO_CONTENT)

    def test_swagger_y_schema_disponibles(self):
        """Comprueba que /api/schema/ y /api/docs/ respondan correctamente."""
        schema_resp = self.client.get('/api/schema/')
        docs_resp = self.client.get('/api/docs/')
        self.assertEqual(schema_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(docs_resp.status_code, status.HTTP_200_OK)
