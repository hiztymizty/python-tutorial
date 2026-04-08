/**
 * App.jsx -- Main Application Component
 * =======================================
 *
 * This is the "layout" component that wraps the entire application.
 * It provides:
 *   1. A navigation header (always visible at the top)
 *   2. Route definitions (which page to show based on the URL)
 *
 * React Router handles the "routing" -- when the URL changes,
 * React Router swaps out the page content without reloading the browser.
 *
 * Routes in this app:
 *   /        --> TaskList (the main task manager page)
 *   /about   --> About page (info about the project)
 */

// Import routing components from React Router:
// - Routes: A container for all route definitions
// - Route: Maps a URL path to a component
// - Link: Like <a> tags but for React Router (no page reload)
import { Routes, Route, Link } from 'react-router-dom';

// Import our page components
import TaskList from './components/TaskList';

// ============================================================
// Styles
// ============================================================

// We use simple inline styles (JavaScript objects) to keep the project
// focused on logic rather than CSS setup. In a real project, you'd
// typically use CSS modules, Tailwind, or styled-components.

// Style for the overall page layout
const layoutStyle = {
  fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
  maxWidth: '700px',        // Limit width for readability
  margin: '0 auto',         // Center the content horizontally
  padding: '0 20px 40px',   // Add some breathing room
  color: '#1a1a2e',         // Dark blue-gray text color
  backgroundColor: '#f0f0f5', // Light gray background
  minHeight: '100vh',       // Fill the full viewport height
};

// Style for the navigation header bar
const headerStyle = {
  display: 'flex',           // Flexbox for horizontal layout
  justifyContent: 'space-between', // Space items across the full width
  alignItems: 'center',     // Vertically center items
  padding: '16px 0',        // Vertical padding
  marginBottom: '24px',     // Space below the header
  borderBottom: '2px solid #e0e0e0', // Subtle bottom border
};

// Style for the app title in the header
const titleStyle = {
  fontSize: '24px',
  fontWeight: 'bold',
  color: '#16213e',         // Dark navy color
  margin: 0,
  textDecoration: 'none',
};

// Style for navigation links
const navStyle = {
  display: 'flex',
  gap: '20px',              // Space between nav links
};

// Style for individual navigation links
const linkStyle = {
  textDecoration: 'none',
  color: '#0f3460',
  fontWeight: '500',
  fontSize: '15px',
  padding: '6px 12px',
  borderRadius: '6px',
  transition: 'background-color 0.2s',
};

// ============================================================
// About Page Component
// ============================================================

/**
 * A simple "About" page that explains the project.
 *
 * This is defined here (instead of a separate file) because it's
 * a simple, static component with no logic or state.
 */
function About() {
  return (
    <div style={{ lineHeight: '1.8' }}>
      <h2 style={{ color: '#16213e' }}>About This Project</h2>
      <p>
        This <strong>Task Manager</strong> is the capstone project for
        Level 10: Full-Stack Development. It demonstrates how a modern
        web application works by combining:
      </p>
      <ul>
        <li><strong>React</strong> -- Frontend user interface (what you see)</li>
        <li><strong>FastAPI</strong> -- Backend API server (processes requests)</li>
        <li><strong>SQLAlchemy</strong> -- ORM for database access (stores data)</li>
        <li><strong>SQLite</strong> -- Lightweight database (persists data to disk)</li>
      </ul>

      <h3 style={{ color: '#16213e', marginTop: '24px' }}>Architecture</h3>
      <pre style={{
        backgroundColor: '#16213e',
        color: '#e0e0e0',
        padding: '16px',
        borderRadius: '8px',
        overflowX: 'auto',
        fontSize: '13px',
        lineHeight: '1.5',
      }}>
{`React (Browser :5173)
  |
  |  HTTP requests (GET, POST, PUT, DELETE)
  v
FastAPI (Server :8000)
  |
  |  SQLAlchemy ORM queries
  v
SQLite (tasks.db file)`}
      </pre>

      <h3 style={{ color: '#16213e', marginTop: '24px' }}>Features</h3>
      <ul>
        <li>Create tasks with a title and optional description</li>
        <li>Mark tasks as complete or incomplete</li>
        <li>Delete tasks you no longer need</li>
        <li>Filter tasks: All, Active, or Completed</li>
      </ul>
    </div>
  );
}

// ============================================================
// Main App Component
// ============================================================

/**
 * The root component of the application.
 *
 * This component is always rendered and provides:
 * 1. The navigation header (always visible)
 * 2. The routed page content (changes based on URL)
 *
 * Component hierarchy:
 *   App
 *   ├── Header (navigation)
 *   └── Routes
 *       ├── / --> TaskList
 *       └── /about --> About
 */
function App() {
  return (
    <div style={layoutStyle}>
      {/* ---- Navigation Header ---- */}
      <header style={headerStyle}>
        {/* App title -- clicking it goes to the home page */}
        <Link to="/" style={titleStyle}>
          Task Manager
        </Link>

        {/* Navigation links */}
        <nav style={navStyle}>
          {/* Link component from React Router -- navigates without page reload.
              Regular <a> tags would cause a full page refresh, losing React state. */}
          <Link to="/" style={linkStyle}>
            Tasks
          </Link>
          <Link to="/about" style={linkStyle}>
            About
          </Link>
        </nav>
      </header>

      {/* ---- Page Content (changes based on URL) ---- */}
      {/* Routes acts as a switch statement for URLs.
          It checks the current URL and renders the matching Route's element. */}
      <Routes>
        {/* When the URL is exactly "/", show the TaskList component */}
        <Route path="/" element={<TaskList />} />

        {/* When the URL is "/about", show the About component */}
        <Route path="/about" element={<About />} />
      </Routes>
    </div>
  );
}

// Export App so main.jsx can import and render it.
export default App;
