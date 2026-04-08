/**
 * main.jsx -- React Application Entry Point
 * ==========================================
 *
 * This is the FIRST JavaScript file that runs when the app loads.
 * It does two things:
 *
 * 1. Finds the <div id="root"> element in index.html
 * 2. Renders our React app inside that div
 *
 * Think of this file as the "ignition key" that starts the React engine.
 * The actual app content is defined in App.jsx -- this file just boots it up.
 */

// React is the library for building user interfaces.
import React from 'react';

// ReactDOM is the bridge between React and the browser's DOM.
// "DOM" = Document Object Model, the browser's representation of the HTML page.
import ReactDOM from 'react-dom/client';

// BrowserRouter enables client-side routing (navigating between pages
// without full page reloads). It watches the browser's URL and tells
// React which component to display.
import { BrowserRouter } from 'react-router-dom';

// Import our main App component -- this contains all the pages and layout.
import App from './App';

// ============================================================
// Render the Application
// ============================================================

// createRoot() creates a React "root" -- the entry point for rendering.
// We pass it the DOM element where React should render (the #root div).
ReactDOM.createRoot(document.getElementById('root')).render(
  // StrictMode is a development helper that:
  //   - Warns about potential problems in your code
  //   - Double-invokes some functions to catch side effects
  //   - Highlights deprecated API usage
  // It has NO effect in production builds -- it's purely for development.
  <React.StrictMode>
    {/* BrowserRouter wraps the entire app to enable routing.
        Every component inside it can use React Router features
        like <Link>, <Route>, and useNavigate(). */}
    <BrowserRouter>
      <App />
    </BrowserRouter>
  </React.StrictMode>
);
