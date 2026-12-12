"""
Configuración de rutas de la aplicación 'courses' utilizando DefaultRouter.
"""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CursoViewSet, InscripcionViewSet, LeccionViewSet

# Enrutador automático de DRF para cursos, lecciones e inscripciones
router = DefaultRouter()
router.register(r'cursos', CursoViewSet, basename='curso')
router.register(r'lecciones', LeccionViewSet, basename='leccion')
router.register(r'inscripciones', InscripcionViewSet, basename='inscripcion')

# Patrones de URL exportados para integrarse bajo el prefijo /api/
urlpatterns = [
    path('', include(router.urls)),
]
