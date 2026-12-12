// Configuración de Vite.js para el proyecto Frontend de EduPlatform LMS
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// Se expone explícitamente el servidor de desarrollo en el puerto 5173
// para coincidir con la política CORS configurada en el backend Django
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    host: 'localhost',
  },
});
