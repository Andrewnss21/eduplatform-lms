/**
 * Componente principal de EduPlatform LMS (Frontend React + Vite.js).
 *
 * Consume los endpoints del backend Django REST Framework:
 * - GET /api/cursos/        -> Listar el catálogo de cursos.
 * - POST /api/token/        -> Autenticar usuario y guardar JWT en localStorage.
 * - POST /api/cursos/       -> Crear un nuevo curso (requiere JWT).
 * - DELETE /api/cursos/:id/ -> Eliminar un curso existente (requiere JWT).
 */

import { useEffect, useState } from 'react';
import api from './api/axiosConfig';
import './App.css';

function App() {
  // Estado para almacenar la lista de cursos obtenida desde Django
  const [cursos, setCursos] = useState([]);
  const [cargando, setCargando] = useState(true);
  const [error, setError] = useState('');
  const [mensaje, setMensaje] = useState('');

  // Estado para controlar la sesión JWT en el cliente
  const [autenticado, setAutenticado] = useState(
    Boolean(localStorage.getItem('access_token'))
  );
  const [credenciales, setCredenciales] = useState({
    username: '',
    password: '',
  });

  // Estado del formulario controlado para crear un nuevo curso
  const [nuevoCurso, setNuevoCurso] = useState({
    titulo: '',
    descripcion: '',
    nivel: 'basico',
    duracion_horas: 4,
  });

  /**
   * Consulta el endpoint GET /api/cursos/ para cargar el catálogo inicial.
   */
  const obtenerCursos = async () => {
    setCargando(true);
    setError('');
    try {
      const respuesta = await api.get('cursos/');
      setCursos(respuesta.data);
    } catch (err) {
      setError('No se pudo conectar con la API de cursos. Verifica que el backend esté activo.');
    } finally {
      setCargando(false);
    }
  };

  // Al montar el componente se carga automáticamente la lista de cursos
  useEffect(() => {
    obtenerCursos();
  }, []);

  /**
   * Inicia sesión contra POST /api/token/ y almacena los tokens JWT en localStorage.
   */
  const manejarLogin = async (evento) => {
    evento.preventDefault();
    setError('');
    setMensaje('');

    try {
      const respuesta = await api.post('token/', credenciales);
      localStorage.setItem('access_token', respuesta.data.access);
      localStorage.setItem('refresh_token', respuesta.data.refresh);
      setAutenticado(true);
      setCredenciales({ username: '', password: '' });
      setMensaje('Sesión JWT iniciada correctamente. Ya puedes crear y eliminar cursos.');
    } catch (err) {
      setError('Credenciales inválidas. Verifica tu usuario y contraseña.');
    }
  };

  /**
   * Cierra la sesión eliminando los tokens JWT almacenados en localStorage.
   */
  const manejarLogout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    setAutenticado(false);
    setMensaje('Sesión cerrada.');
  };

  /**
   * Envía una petición POST /api/cursos/ para registrar un nuevo curso en el LMS.
   */
  const manejarCrearCurso = async (evento) => {
    evento.preventDefault();
    setError('');
    setMensaje('');

    if (!autenticado) {
      setError('Debes iniciar sesión con JWT antes de crear un curso.');
      return;
    }

    try {
      const payload = {
        ...nuevoCurso,
        duracion_horas: Number(nuevoCurso.duracion_horas),
      };
      const respuesta = await api.post('cursos/', payload);
      // Agrega el curso recién creado al inicio de la lista en pantalla
      setCursos((prev) => [respuesta.data, ...prev]);
      setNuevoCurso({
        titulo: '',
        descripcion: '',
        nivel: 'basico',
        duracion_horas: 4,
      });
      setMensaje(`Curso "${respuesta.data.titulo}" creado exitosamente.`);
    } catch (err) {
      if (err.response && err.response.status === 401) {
        setAutenticado(false);
        setError('Tu sesión JWT expiró. Inicia sesión nuevamente.');
      } else {
        setError('Error al crear el curso. Revisa los campos ingresados.');
      }
    }
  };

  /**
   * Envía una petición DELETE /api/cursos/<id>/ para eliminar un curso por su ID.
   */
  const manejarEliminarCurso = async (cursoId, titulo) => {
    setError('');
    setMensaje('');

    if (!autenticado) {
      setError('Debes iniciar sesión con JWT para eliminar cursos.');
      return;
    }

    try {
      await api.delete(`cursos/${cursoId}/`);
      // Filtra el curso eliminado del estado local para reflejar el cambio al instante
      setCursos((prev) => prev.filter((curso) => curso.id !== cursoId));
      setMensaje(`Curso "${titulo}" eliminado correctamente.`);
    } catch (err) {
      if (err.response && err.response.status === 401) {
        setAutenticado(false);
        setError('Tu sesión JWT expiró. Inicia sesión nuevamente.');
      } else {
        setError('No se pudo eliminar el curso seleccionado.');
      }
    }
  };

  return (
    <div className="app-container">
      {/* Encabezado principal con estado de autenticación JWT */}
      <header className="app-header">
        <div>
          <h1>EduPlatform LMS</h1>
          <p className="subtitle">Gestión de Cursos con Django REST Framework + React</p>
        </div>

        <div className="auth-badge-box">
          <span className={`badge ${autenticado ? 'badge-ok' : 'badge-warn'}`}>
            {autenticado ? 'JWT Activo' : 'Modo Lectura'}
          </span>
          {autenticado && (
            <button type="button" className="btn btn-secondary" onClick={manejarLogout}>
              Cerrar sesión
            </button>
          )}
        </div>
      </header>

      {/* Mensajes de retroalimentación de éxito o error */}
      {error && <div className="alert alert-error">{error}</div>}
      {mensaje && <div className="alert alert-success">{mensaje}</div>}

      {/* Panel de inicio de sesión JWT si el usuario aún no está autenticado */}
      {!autenticado && (
        <section className="card">
          <h2>Iniciar sesión (JWT)</h2>
          <p className="helper-text">
            Inicia sesión para obtener un token Bearer y habilitar la creación y eliminación de cursos.
          </p>
          <form className="inline-form" onSubmit={manejarLogin}>
            <input
              type="text"
              placeholder="Usuario"
              value={credenciales.username}
              onChange={(e) => setCredenciales({ ...credenciales, username: e.target.value })}
              required
            />
            <input
              type="password"
              placeholder="Contraseña"
              value={credenciales.password}
              onChange={(e) => setCredenciales({ ...credenciales, password: e.target.value })}
              required
            />
            <button type="submit" className="btn btn-primary">
              Obtener Token JWT
            </button>
          </form>
        </section>
      )}

      {/* Grid principal: formulario de creación a la izquierda y catálogo a la derecha */}
      <main className="main-grid">
        <section className="card">
          <h2>Crear Nuevo Curso (POST)</h2>
          <form className="course-form" onSubmit={manejarCrearCurso}>
            <label>
              Título del curso
              <input
                type="text"
                placeholder="Ej. Arquitectura de APIs con Django"
                value={nuevoCurso.titulo}
                onChange={(e) => setNuevoCurso({ ...nuevoCurso, titulo: e.target.value })}
                required
              />
            </label>

            <label>
              Descripción
              <textarea
                rows="3"
                placeholder="Describe los objetivos y contenido del curso..."
                value={nuevoCurso.descripcion}
                onChange={(e) => setNuevoCurso({ ...nuevoCurso, descripcion: e.target.value })}
                required
              />
            </label>

            <div className="form-row">
              <label>
                Nivel
                <select
                  value={nuevoCurso.nivel}
                  onChange={(e) => setNuevoCurso({ ...nuevoCurso, nivel: e.target.value })}
                >
                  <option value="basico">Básico</option>
                  <option value="intermedio">Intermedio</option>
                  <option value="avanzado">Avanzado</option>
                </select>
              </label>

              <label>
                Duración (horas)
                <input
                  type="number"
                  min="1"
                  value={nuevoCurso.duracion_horas}
                  onChange={(e) =>
                    setNuevoCurso({ ...nuevoCurso, duracion_horas: e.target.value })
                  }
                  required
                />
              </label>
            </div>

            <button type="submit" className="btn btn-primary" disabled={!autenticado}>
              {autenticado ? 'Publicar Curso' : 'Inicia sesión para crear'}
            </button>
          </form>
        </section>

        <section className="card">
          <div className="section-header">
            <h2>Catálogo de Cursos (GET / DELETE)</h2>
            <button type="button" className="btn btn-secondary" onClick={obtenerCursos}>
              Actualizar
            </button>
          </div>

          {cargando ? (
            <p className="helper-text">Cargando cursos desde el backend...</p>
          ) : cursos.length === 0 ? (
            <p className="helper-text">
              Aún no hay cursos registrados. Inicia sesión y crea el primero.
            </p>
          ) : (
            <ul className="course-list">
              {cursos.map((curso) => (
                <li key={curso.id} className="course-item">
                  <div className="course-info">
                    <div className="course-title-row">
                      <h3>{curso.titulo}</h3>
                      <span className="level-tag">{curso.nivel}</span>
                    </div>
                    <p>{curso.descripcion}</p>
                    <small>
                      Instructor: <strong>{curso.instructor_nombre || 'Sin asignar'}</strong> ·{' '}
                      {curso.duracion_horas} h · Lecciones: {curso.total_lecciones ?? 0}
                    </small>
                  </div>

                  <button
                    type="button"
                    className="btn btn-danger"
                    onClick={() => manejarEliminarCurso(curso.id, curso.titulo)}
                    disabled={!autenticado}
                    title={
                      autenticado
                        ? 'Eliminar curso'
                        : 'Inicia sesión con JWT para eliminar cursos'
                    }
                  >
                    Eliminar
                  </button>
                </li>
              ))}
            </ul>
          )}
        </section>
      </main>
    </div>
  );
}

export default App;
