# EduPlatform LMS - Plataforma Educativa (Etapa 2: Backend DRF + Frontend React)

Proyecto desarrollado para **EduPlatform LMS**, evolucionado en dos etapas sobre el **Modelo de Desarrollo en V**:

- **Etapa 1 (Base RBAC):** Aplicación Django con autenticación por roles (`accounts`), base de datos SQLite y documentación metodológica en `/docs`.
- **Etapa 2 (Arquitectura Desacoplada):** API RESTful en **Django REST Framework** (`/backend`) con autenticación global **JWT**, **CORS** y documentación automática **Swagger/OpenAPI**, consumida por un cliente SPA moderno en **React + Vite.js + Axios** (`/frontend`).

---

## Arquitectura del Proyecto

```text
eduplatform/
├── docs/                         # Documentación y diagramas metodológicos (Modelo en V)
├── backend/                      # API RESTful con Django 5.2 + Django REST Framework
│   ├── config/                   # Configuración global (settings.py, urls.py, wsgi/asgi)
│   ├── accounts/                 # Módulo RBAC heredado de la Etapa 1 (sesiones y templates)
│   ├── users/                    # App modular de Usuarios (estudiantes/instructores) y Perfiles
│   ├── courses/                  # App modular de Cursos, Lecciones e Inscripciones
│   ├── templates/                # Plantillas HTML de la Etapa 1
│   ├── db.sqlite3                # Base de datos SQLite ampliada con las tablas del LMS
│   ├── manage.py                 # Utilidad administrativa de Django
│   └── requirements.txt          # Dependencias exactas del backend
├── frontend/                     # Cliente web SPA con React + Vite.js
│   ├── src/
│   │   ├── api/axiosConfig.js    # Instancia Axios e interceptor JWT (Authorization: Bearer)
│   │   ├── App.jsx               # Interfaz CRUD de cursos (GET, POST, DELETE) y login JWT
│   │   └── main.jsx              # Punto de entrada de React
│   ├── package.json              # Dependencias y scripts de Vite/React
│   └── vite.config.js            # Configuración del servidor de desarrollo (puerto 5173)
├── .gitignore                    # Exclusión de venv/, __pycache__/, *.sqlite3, node_modules/, dist/
├── docker-compose.yml            # Orquestación opcional con Docker apuntando a ./backend
└── README.md                     # Documentación técnica y guía de ejecución
```

---

## Flujo Secuencial de Funcionamiento

1. **Capa de Datos y Modelos (`/backend`)**:
   - `users.PerfilUsuario`: Extiende el modelo `User` mediante relación `OneToOneField` distinguiendo roles (`estudiante`, `instructor`) y auditoría (`creado_en`).
   - `courses.Curso`: Cursos dictados por un `instructor` (`ForeignKey` a `User`).
   - `courses.Leccion`: Unidades temáticas asociadas a un `Curso` (`ForeignKey` a `Curso`).
   - `courses.Inscripcion`: Matrícula única de un `estudiante` en un `Curso` con seguimiento de estado y progreso.
2. **Serialización, Permisos y Enrutamiento (`/api/`)**:
   - `ModelSerializer` valida y transforma cada entidad a JSON.
   - `ModelViewSet` expone operaciones CRUD completas (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) protegidas con `IsAuthenticatedOrReadOnly` (cursos/lecciones) e `IsAuthenticated` (usuarios, perfiles e inscripciones).
   - `DefaultRouter` registra automáticamente los endpoints bajo `/api/`.
3. **Seguridad y Documentación**:
   - **JWT (`SimpleJWT`)**: `POST /api/token/` emite `access` y `refresh`; `POST /api/token/refresh/` renueva el token.
   - **CORS (`django-cors-headers`)**: Habilita peticiones desde `http://localhost:5173`.
   - **Swagger / OpenAPI (`drf-spectacular`)**: Esquema en `/api/schema/` e interfaz interactiva en `/api/docs/`.
4. **Cliente Web (`/frontend`)**:
   - `src/api/axiosConfig.js` apunta a `http://127.0.0.1:8000/api/` e inyecta automáticamente `Authorization: Bearer <token>` desde `localStorage`.
   - `src/App.jsx` consume `GET /api/cursos/`, `POST /api/token/`, `POST /api/cursos/` y `DELETE /api/cursos/{id}/`.

---

## Guía de Ejecución Local

### 1. Levantar el Backend (Django REST Framework)

Desde la raíz del proyecto, entra a `/backend`, activa el entorno virtual, aplica migraciones y arranca el servidor:

**En Windows (PowerShell):**
```powershell
cd backend
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

**En Linux / macOS:**
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

El backend quedará disponible en:
- **API Root:** `http://127.0.0.1:8000/api/`
- **Swagger UI:** `http://127.0.0.1:8000/api/docs/`
- **Esquema OpenAPI:** `http://127.0.0.1:8000/api/schema/`
- **Tokens JWT:** `http://127.0.0.1:8000/api/token/`

### 2. Levantar el Frontend (React + Vite.js)

En una segunda terminal, desde la raíz del proyecto, entra a `/frontend`, instala dependencias e inicia Vite:

```bash
cd frontend
npm install
npm run dev
```

La interfaz web quedará disponible en:
- **Frontend React:** `http://localhost:5173/`

---

## Endpoints Principales de la API

| Método | Ruta | Descripción | Permiso |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/token/` | Obtener par de tokens JWT (`access`, `refresh`) | Público |
| `POST` | `/api/token/refresh/` | Renovar token de acceso JWT | Público |
| `GET` | `/api/docs/` | Documentación interactiva Swagger UI | Público |
| `GET` / `POST` | `/api/cursos/` | Listar o crear cursos | Lectura pública / JWT escritura |
| `GET` / `PUT` / `DELETE` | `/api/cursos/{id}/` | Detalle, actualización o eliminación de curso | Lectura pública / JWT escritura |
| `GET` / `POST` / `PUT` / `DELETE` | `/api/lecciones/` | Gestión CRUD de lecciones | Lectura pública / JWT escritura |
| `GET` / `POST` / `PUT` / `DELETE` | `/api/inscripciones/` | Gestión CRUD de inscripciones | Autenticado (JWT) |
| `GET` / `POST` / `PUT` / `DELETE` | `/api/usuarios/` | Gestión CRUD de usuarios | Autenticado (JWT) |
| `GET` / `POST` / `PUT` / `DELETE` | `/api/perfiles/` | Gestión CRUD de perfiles LMS | Autenticado (JWT) |

---

## Metodología de Desarrollo: Modelo en V e Infografías

Se mantiene el **Modelo de Desarrollo en V** como marco metodológico base:

- **Etapa 1 (Fase Descendente):** [`docs/infografia_modelo_v.jpg`](docs/infografia_modelo_v.jpg)
- **Etapa 2 (Arquitectura RESTful y Frontend):** [`docs/infografia_modulo_ii.jpg`](docs/infografia_modulo_ii.jpg)

![Arquitectura RESTful y Frontend en el Modelo en V](docs/infografia_modulo_ii.jpg)

```text
[ Análisis de Requisitos ] ------------------------------> ( Pruebas de Aceptación )
       \                                                              /
    [ Análisis del Sistema ] ----------------------------> ( Pruebas del Sistema )
           \                                                      /
        [ Diseño de Software / Arquitectura ] ---------> ( Pruebas de Integración )
               \                                              /
            [ Diseño de Módulos ] ------------------> ( Pruebas Unitarias )
                   \                                      /
                    \-----> [ Punto de Inflexión ] <-----/
                             ( Codificación / Build )
```
