# EduPlatform - Plataforma de Gestión de Cursos y Talleres Cortos (Mini LMS)

Proyecto desarrollado para el subproyecto **Desarrollo de Aplicaciones I (Módulo I)**. Implementación de una plataforma web con backend en Django, arquitectura en contenedores Docker y control de acceso basado en roles (RBAC).

---

## Metodología de Desarrollo: Modelo en V (Fase Descendente - Verificación)

Se utiliza el **Modelo de Desarrollo en V** como marco metodológico. La fase descendente descompone sistemáticamente los requerimientos del sistema en especificaciones técnicas previas a la fase de construcción del software.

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