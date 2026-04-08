// vite.config.js -- Vite Configuration
// ======================================
// Vite is the build tool and development server for our React app.
// This file tells Vite how to handle our project.

import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// https://vitejs.dev/config/
export default defineConfig({
  // Plugins extend Vite's capabilities.
  // The react() plugin enables:
  //   - JSX transformation (converting <div> syntax to JavaScript)
  //   - Fast Refresh (instant updates in the browser when you save a file)
  plugins: [react()],
});
