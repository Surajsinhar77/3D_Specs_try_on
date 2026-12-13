import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
  plugins: [react(), tailwindcss()],
  optimizeDeps: {
    // MediaPipe ships its own wasm loader; pre-bundling it can break the lookup.
    exclude: ['@mediapipe/tasks-vision'],
  },
});
