"""
Configuración principal de Django para el proyecto eduplatform-lms.

Incluye la configuración heredada de la Etapa 1 (autenticación RBAC con templates)
y la integración de la Etapa 2 con Django REST Framework, CORS, JWT y Swagger/OpenAPI.
"""

from datetime import timedelta
from pathlib import Path

# Ruta base del proyecto backend (carpeta /backend)
BASE_DIR = Path(__file__).resolve().parent.parent


# Clave secreta para entornos de desarrollo (en producción debe cargarse desde variables de entorno)
SECRET_KEY = 'django-insecure-r8fr-9p@64dbg!&az-+ysmcvse%9m^z2g8zott^)vc$sklk_7z'

# Modo de depuración activo únicamente para desarrollo local
DEBUG = True

# Hosts permitidos para atender peticiones HTTP
ALLOWED_HOSTS = ['localhost', '127.0.0.1']


# Definición de aplicaciones instaladas en el proyecto
INSTALLED_APPS = [
    # Aplicaciones nativas del núcleo de Django
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Librerías de terceros para la API REST, CORS, JWT y documentación OpenAPI
    'rest_framework',
    'corsheaders',
    'rest_framework_simplejwt',
    'drf_spectacular',

    # Aplicaciones modulares locales del LMS
    'accounts.apps.AccountsConfig',  # Módulo base de cuentas y perfiles RBAC (Etapa 1)
    'users.apps.UsersConfig',        # Gestión API de usuarios (estudiantes e instructores) y perfiles
    'courses.apps.CoursesConfig',    # Gestión API de cursos, lecciones e inscripciones
]

# Cadena de middlewares ejecutados en cada petición/respuesta HTTP
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    # CorsMiddleware debe ubicarse lo más arriba posible, antes de CommonMiddleware
    'corsheaders.middleware.CorsMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Módulo raíz encargado del enrutamiento de URLs
ROOT_URLCONF = 'config.urls'

# Configuración del motor de plantillas HTML (conservado para vistas tradicionales de accounts)
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Punto de entrada WSGI para servidores de aplicaciones Python
WSGI_APPLICATION = 'config.wsgi.application'


# Configuración de la base de datos SQLite existente (se respeta y amplía el esquema previo)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Validadores de seguridad para las contraseñas de usuarios
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Configuración regional e idioma del proyecto
LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True


# Ruta base para archivos estáticos
STATIC_URL = 'static/'

# Tipo de clave primaria automática por defecto para los modelos
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Redirecciones de autenticación basadas en sesiones (Etapa 1)
LOGIN_REDIRECT_URL = 'dashboard'
LOGOUT_REDIRECT_URL = 'home'
LOGIN_URL = 'login'


# ==============================================================================
# CONFIGURACIÓN DE DJANGO REST FRAMEWORK, JWT, CORS Y SWAGGER (ETAPA 2)
# ==============================================================================

# Configuración global de Django REST Framework
REST_FRAMEWORK = {
    # Autenticación global mediante JSON Web Tokens (JWT) y soporte opcional de sesión para navegador
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ),
    # Política de permisos base: lectura pública o escritura autenticada por defecto
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ),
    # Generador automático de esquema OpenAPI 3 mediante drf-spectacular
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}

# Configuración de tiempos de vida y encabezado para los tokens JWT
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
    'AUTH_HEADER_TYPES': ('Bearer',),
}

# Configuración de CORS para permitir peticiones desde el frontend en React + Vite (puerto 5173)
CORS_ALLOWED_ORIGINS = [
    'http://localhost:5173',
    'http://127.0.0.1:5173',
]

# Metadatos de la documentación automática Swagger/OpenAPI generada por drf-spectacular
SPECTACULAR_SETTINGS = {
    'TITLE': 'EduPlatform LMS API',
    'DESCRIPTION': (
        'API RESTful de la Plataforma Educativa (LMS) para la gestión modular de '
        'usuarios, perfiles, cursos, lecciones e inscripciones con autenticación JWT.'
    ),
    'VERSION': '2.0.0',
    'SERVE_INCLUDE_SCHEMA': False,
}
