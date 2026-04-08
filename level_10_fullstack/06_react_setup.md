# Level 10 - Lesson 6: Setting Up a React Project

> **Real-life analogy:** Before you can cook a meal, you need a kitchen. You need a stove, a fridge, pots, pans, and ingredients. Setting up a React project is like setting up your kitchen -- you install the tools (Node.js), use a recipe generator (Vite) to create your project structure, and then start cooking (coding).

## What You'll Learn
- What Node.js and npm are (and why React needs them)
- How to create a React project using Vite
- Understanding the project structure
- Running your first React app
- Step-by-step walkthrough of every command

---

## 1. Prerequisites: Node.js and npm

### What Is Node.js?

Node.js lets you run JavaScript OUTSIDE of a browser. Normally, JavaScript only works inside web browsers. Node.js changed that.

> **Python analogy:** You know how you install Python and then run `python my_script.py`? Node.js is the same thing for JavaScript -- install it, then you can run `node my_script.js`.

### What Is npm?

npm (Node Package Manager) is like **pip for JavaScript**. It lets you install libraries (called "packages") that other people have written.

| Python | JavaScript |
|--------|------------|
| `pip install requests` | `npm install axios` |
| `pip install flask` | `npm install express` |
| `requirements.txt` | `package.json` |
| `pip freeze` | `npm list` |
| PyPI (pypi.org) | npm registry (npmjs.com) |

### Installing Node.js

1. Go to [https://nodejs.org](https://nodejs.org)
2. Download the **LTS** (Long Term Support) version -- this is the stable one
3. Run the installer (click Next through everything)
4. Verify it worked by opening your terminal:

```bash
node --version
# Should show something like: v20.11.0

npm --version
# Should show something like: 10.2.4
```

If both commands show version numbers, you're ready!

---

## 2. Creating a React Project with Vite

**Vite** (pronounced "veet", French for "fast") is a build tool that creates and runs React projects. It's the recommended way to start a new React project in 2024+.

> **Why Vite?** The older tool (`create-react-app`) is outdated and slow. Vite is modern, fast, and simple.

### Step 1: Create the Project

Open your terminal and navigate to where you want your project:

```bash
# Navigate to where you want the project
cd ~/projects

# Create a new React project called "my-app"
npm create vite@latest my-app -- --template react
```

Let's break this command down:
- `npm create` -- tells npm to create something
- `vite@latest` -- use the latest version of Vite
- `my-app` -- the name of your project folder
- `--` -- separates npm flags from Vite flags
- `--template react` -- use the React template (not Vue, Svelte, etc.)

### Step 2: Install Dependencies

```bash
# Move into the project folder
cd my-app

# Install all the packages listed in package.json
npm install
```

This downloads React and all other dependencies into a `node_modules` folder. It's like running `pip install -r requirements.txt`.

**Note:** `node_modules` will be HUGE (hundreds of megabytes). This is normal. It's always listed in `.gitignore` so it's never committed to git.

### Step 3: Start the Development Server

```bash
npm run dev
```

You'll see output like:

```
  VITE v5.0.0  ready in 300 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: http://192.168.1.100:5173/
  ➜  press h + enter to show help
```

Open `http://localhost:5173/` in your browser. You should see the Vite + React welcome page with a spinning logo!

> **Python analogy:** This is like running `uvicorn main:app --reload` for FastAPI. The `--reload` equivalent is built in -- when you change code, the page updates automatically. This is called **Hot Module Replacement (HMR)**.

### Step 4: Stop the Server

Press `Ctrl + C` in the terminal to stop the server.

---

## 3. Project Structure Explained

After creating the project, you'll see this file structure:

```
my-app/
├── node_modules/        # Installed packages (like Python's venv)
├── public/              # Static files (images, icons)
│   └── vite.svg
├── src/                 # YOUR CODE GOES HERE
│   ├── assets/          # Images, fonts, etc.
│   │   └── react.svg
│   ├── App.css          # Styles for App component
│   ├── App.jsx          # Main App component ← YOU'LL EDIT THIS A LOT
│   ├── index.css        # Global styles
│   └── main.jsx         # Entry point ← Where React starts
├── .gitignore           # Files git should ignore
├── index.html           # The ONE HTML file ← React injects into this
├── package.json         # Project config & dependencies (like requirements.txt)
├── package-lock.json    # Exact versions of dependencies
└── vite.config.js       # Vite configuration
```

### The Key Files

#### `index.html` -- The Entry Point
```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Vite + React</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
```

Notice `<div id="root"></div>` -- this is where your ENTIRE React app will be injected. One div to rule them all.

#### `src/main.jsx` -- Where React Starts
```jsx
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
```

This file:
1. Imports React and ReactDOM
2. Imports your main `App` component
3. Finds the `<div id="root">` in index.html
4. Renders your `<App />` component inside it

You almost never need to change this file.

#### `src/App.jsx` -- Your Main Component
```jsx
import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'

function App() {
  const [count, setCount] = useState(0)

  return (
    <>
      <div>
        <a href="https://vite.dev" target="_blank">
          <img src={viteLogo} className="logo" alt="Vite logo" />
        </a>
        <a href="https://react.dev" target="_blank">
          <img src={reactLogo} className="logo react" alt="React logo" />
        </a>
      </div>
      <h1>Vite + React</h1>
      <div className="card">
        <button onClick={() => setCount((count) => count + 1)}>
          count is {count}
        </button>
        <p>
          Edit <code>src/App.jsx</code> and save to test HMR
        </p>
      </div>
      <p className="read-the-docs">
        Click on the Vite and React logos to learn more
      </p>
    </>
  )
}

export default App
```

This is the component you see in the browser. We'll replace this with our own code in the next lesson.

#### `package.json` -- Project Configuration
```json
{
  "name": "my-app",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.2.0",
    "vite": "^5.0.0"
  }
}
```

Key sections:
- `scripts` -- commands you can run (`npm run dev`, `npm run build`)
- `dependencies` -- packages your app needs to run
- `devDependencies` -- packages only needed during development

> **Python analogy:**
> - `dependencies` = packages in your `requirements.txt`
> - `devDependencies` = packages like `pytest` or `black` that you only use during development
> - `scripts` = like `Makefile` commands or scripts in `pyproject.toml`

---

## 4. Your First Edit

Let's make a change to see hot reloading in action.

### Step 1: Open `src/App.jsx` in your editor

### Step 2: Replace ALL the code with:

```jsx
function App() {
  return (
    <div>
      <h1>Hello, React!</h1>
      <p>I built this with React and Vite.</p>
    </div>
  )
}

export default App
```

### Step 3: Save the file

If your dev server is running (`npm run dev`), the browser updates instantly! No manual refresh needed.

---

## 5. Common npm Commands Reference

| Command | What It Does | Python Equivalent |
|---------|-------------|-------------------|
| `npm install` | Install all dependencies | `pip install -r requirements.txt` |
| `npm install axios` | Install a specific package | `pip install requests` |
| `npm uninstall axios` | Remove a package | `pip uninstall requests` |
| `npm run dev` | Start development server | `uvicorn main:app --reload` |
| `npm run build` | Build for production | `python setup.py build` |
| `npm list` | Show installed packages | `pip list` |
| `npx some-tool` | Run a package without installing | `pipx run some-tool` |

---

## 6. Troubleshooting Common Issues

### "node: command not found"
Node.js isn't installed or isn't in your PATH. Reinstall from nodejs.org and restart your terminal.

### "npm ERR! code EACCES" (Mac/Linux)
Permission issue. Don't use `sudo`! Instead, fix npm permissions:
```bash
mkdir ~/.npm-global
npm config set prefix '~/.npm-global'
# Add to your ~/.bashrc or ~/.zshrc:
# export PATH=~/.npm-global/bin:$PATH
```

### Port 5173 is already in use
Another process is using that port. Either stop it or change the port:
```bash
# In vite.config.js, add:
export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000  // Use a different port
  }
})
```

### The page is blank
Check the browser console (F12 or Ctrl+Shift+I) for errors. Common issues:
- Typo in component name
- Missing `export default`
- Syntax error in JSX

---

## Key Takeaways

1. **Node.js** lets you run JavaScript outside the browser, **npm** is its package manager (like pip)
2. **Vite** creates and runs React projects -- use `npm create vite@latest my-app -- --template react`
3. After creating, always run `npm install` to download dependencies
4. `npm run dev` starts the development server with hot reloading
5. Your code lives in the `src/` folder, mainly in `.jsx` files
6. `main.jsx` is the entry point that renders `App.jsx` into `index.html`
7. The `node_modules` folder is huge but auto-generated -- never commit it to git

---

## Try It Yourself

1. Install Node.js if you haven't already
2. Create a new React project with Vite
3. Run `npm run dev` and see the default page
4. Edit `App.jsx` to show your name and a short bio
5. Add a second paragraph and watch the page update automatically
