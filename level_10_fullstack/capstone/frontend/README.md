# Task Manager -- Frontend (React + Vite)

## Prerequisites

- **Node.js** (version 18 or higher) -- download from https://nodejs.org/
- Verify installation: `node --version` and `npm --version`

## Setup Options

### Option A: Use This Directory Directly (Recommended)

Since the source files are already here, you can install and run directly:

```bash
# Navigate to the frontend directory
cd frontend

# Install all dependencies listed in package.json
npm install

# Start the development server
npm run dev
```

The app will be running at **http://localhost:5173**.

### Option B: Create a Fresh Vite Project and Copy Files

If you prefer to start from scratch (good for learning the setup process):

```bash
# 1. Create a new Vite + React project
npm create vite@latest task-manager -- --template react

# 2. Navigate into the new project
cd task-manager

# 3. Install base dependencies
npm install

# 4. Install additional dependencies we need
npm install axios react-router-dom

# 5. Copy the source files from this directory:
#    - Replace src/main.jsx with our main.jsx
#    - Replace src/App.jsx with our App.jsx
#    - Copy src/api.js into src/
#    - Copy src/components/ folder into src/
#    - Replace index.html with our index.html

# 6. Start the dev server
npm run dev
```

## Available Scripts

- `npm run dev` -- Start the development server (with hot reload)
- `npm run build` -- Build for production (creates dist/ folder)
- `npm run preview` -- Preview the production build locally

## Important

Make sure the **backend server** is running at http://localhost:8000
before using the frontend, or API calls will fail!
