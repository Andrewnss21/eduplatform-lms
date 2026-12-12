"""
Enrutamiento principal de URLs para el proyecto eduplatform-lms.

Mantiene las rutas web tradicionales de 'accounts' (Etapa 1) y expone
la API RESTful bajo /api/, la autenticación JWT (/api/token/) y
la documentación interactiva Swagger/OpenAPI (/api/schema/ y /api/docs/).
"""

from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from courses.urls import router as courses_router
from users.urls import router as users_router

# Enrutador maestro bajo /api/ que consolida las rutas registradas en cada app modular
api_router = DefaultRouter()
api_router.registry.extend(users_router.registry)
api_router.registry.extend(courses_router.registry)

urlpatterns = [
    # Panel administrativo de Django
    path('admin/', admin.site.urls),

    # Rutas tradicionales de la Etapa 1 (autenticación basada en sesiones y templates)
    path('', include('accounts.urls')),

    # Rutas de la API RESTful generadas con DefaultRouter bajo /api/
    path('api/', include(api_router.urls)),

    # Endpoints de autenticación JWT (obtención y refresco de tokens)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Endpoints de documentación automática OpenAPI 3 / Swagger UI
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]
