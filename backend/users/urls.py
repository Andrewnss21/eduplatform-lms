"""
Configuración de rutas de la aplicación 'users' utilizando DefaultRouter.
"""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import PerfilUsuarioViewSet, UsuarioViewSet

# Enrutador automático de DRF para generar las rutas REST de usuarios y perfiles
router = DefaultRouter()
router.register(r'usuarios', UsuarioViewSet, basename='usuario')
router.register(r'perfiles', PerfilUsuarioViewSet, basename='perfil')

# Patrones de URL exportados para su inclusión en la configuración principal
urlpatterns = [
    path('', include(router.urls)),
]
