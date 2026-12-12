/**
 * Configuración centralizada de Axios para comunicarse con el backend Django REST Framework.
 *
 * - Define la URL base hacia la API (/api/).
 * - Intercepta cada petición saliente para adjuntar el token JWT almacenado en localStorage.
 */

import axios from 'axios';

// Instancia personalizada de Axios apuntando al servidor local de Django
const api = axios.create({
  baseURL: 'http://127.0.0.1:8000/api/',
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interceptor de peticiones: se ejecuta antes de enviar cualquier solicitud HTTP
api.interceptors.request.use(
  (config) => {
    // Recupera el token de acceso JWT almacenado en el navegador tras iniciar sesión
    const token = localStorage.getItem('access_token') || localStorage.getItem('token');

    // Si existe un token válido, se añade al encabezado Authorization con el esquema Bearer
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Interceptor de respuestas: detecta sesiones expiradas (HTTP 401)
api.interceptors.response.use(
  (response) => response,
  (error) => {
    // Si el servidor responde 401 con token caducado, limpia los tokens locales
    if (error.response && error.response.status === 401) {
      const hadToken = Boolean(localStorage.getItem('access_token'));
      if (hadToken) {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
      }
    }
    return Promise.reject(error);
  }
);

export default api;
