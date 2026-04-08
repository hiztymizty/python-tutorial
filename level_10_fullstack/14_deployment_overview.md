# Level 10 - Lesson 14: Deployment Overview

> **Real-life analogy:** You've been cooking in your home kitchen (localhost). Now you want to open a restaurant so everyone can eat your food. Deploying your app is like moving from your home kitchen to a real restaurant location. The frontend (dining room) goes to one service, the backend (kitchen) goes to another, and they connect over the internet instead of localhost.

## What You'll Learn
- What "deploying" means
- Where to deploy your React frontend (Vercel, Netlify)
- Where to deploy your FastAPI backend (Railway, Render)
- Environment variables in production
- The general deployment workflow

**Note:** This is an overview to give you the big picture. Each platform has detailed documentation for step-by-step instructions.

---

## 1. What Does "Deploying" Mean?

Right now, your app only works on YOUR computer:
- React at `http://localhost:5173` -- only you can see it
- FastAPI at `http://localhost:8000` -- only you can see it

**Deploying** means putting your app on a server connected to the internet, so anyone with the URL can access it:
- React at `https://my-app.vercel.app` -- anyone can see it
- FastAPI at `https://my-api.railway.app` -- anyone can access it

### What Changes in Production

| | Development | Production |
|---|-----------|-----------|
| Frontend URL | `localhost:5173` | `my-app.vercel.app` |
| Backend URL | `localhost:8000` | `my-api.railway.app` |
| Database | SQLite (file) | PostgreSQL (usually) |
| Environment | Your computer | Cloud server |
| CORS origin | `localhost:5173` | `my-app.vercel.app` |
| API URL in React | `localhost:8000` | `my-api.railway.app` |

---

## 2. Frontend Deployment: Vercel or Netlify

React apps are **static** after building -- they're just HTML, CSS, and JavaScript files. This makes them very easy (and free) to deploy.

### Building Your React App for Production

```bash
npm run build
```

This creates a `dist/` folder with optimized files:
```
dist/
├── index.html
├── assets/
│   ├── index-abc123.js    # Your code, minified
│   └── index-def456.css   # Your styles, minified
```

These files are what gets deployed.

### Option A: Vercel (Recommended)

[Vercel](https://vercel.com) is made by the creators of Next.js. Deploying a React app takes about 2 minutes.

**Steps:**
1. Push your code to GitHub
2. Go to [vercel.com](https://vercel.com) and sign in with GitHub
3. Click "New Project"
4. Select your repository
5. Vercel auto-detects it's a Vite/React project
6. Click "Deploy"
7. Your app is live at `https://your-project.vercel.app`

**Features:**
- Free tier is generous (hobby projects)
- Automatic deploys when you push to GitHub
- Custom domains supported
- Environment variables in the dashboard

### Option B: Netlify

[Netlify](https://netlify.com) is another excellent option, very similar to Vercel.

**Steps:**
1. Push your code to GitHub
2. Go to [netlify.com](https://netlify.com) and sign in with GitHub
3. Click "New site from Git"
4. Select your repository
5. Set build command: `npm run build`
6. Set publish directory: `dist`
7. Click "Deploy site"
8. Your app is live at `https://random-name.netlify.app`

### Setting the API URL for Production

In your React project, create a `.env.production` file:

```
VITE_API_URL=https://my-api.railway.app/api
```

In your code:
```javascript
// src/api.js
const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000/api";
```

Vite automatically uses `.env.production` when you run `npm run build`.

---

## 3. Backend Deployment: Railway or Render

FastAPI needs a server that runs Python. These services provide that.

### Option A: Railway

[Railway](https://railway.app) is modern and developer-friendly.

**Steps:**
1. Push your backend code to GitHub
2. Go to [railway.app](https://railway.app) and sign in with GitHub
3. Click "New Project" -> "Deploy from GitHub repo"
4. Select your repository
5. Railway detects it's a Python project
6. Add a start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
7. Add environment variables if needed
8. Your API is live at `https://your-project.up.railway.app`

**Important files for Railway:**
```
backend/
├── main.py
├── requirements.txt      # Railway uses this to install dependencies
├── Procfile              # Optional: specifies start command
└── runtime.txt           # Optional: specifies Python version
```

`Procfile`:
```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

`runtime.txt`:
```
python-3.11.7
```

### Option B: Render

[Render](https://render.com) offers a free tier for web services.

**Steps:**
1. Push your backend code to GitHub
2. Go to [render.com](https://render.com) and sign in with GitHub
3. Click "New" -> "Web Service"
4. Connect your repository
5. Set build command: `pip install -r requirements.txt`
6. Set start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
7. Select the free tier
8. Click "Create Web Service"

**Note:** Free tier services on Render spin down after 15 minutes of inactivity. The first request after that takes ~30 seconds to "wake up."

---

## 4. Environment Variables in Production

Environment variables store sensitive configuration that shouldn't be in your code:

### What to Put in Environment Variables
- Database connection strings
- API keys (Stripe, SendGrid, etc.)
- Secret keys for authentication
- The frontend URL (for CORS)

### Setting Them

**Vercel/Netlify (Frontend):**
- Go to project settings -> Environment Variables
- Add `VITE_API_URL` = `https://my-api.railway.app/api`

**Railway/Render (Backend):**
- Go to project settings -> Environment Variables
- Add `DATABASE_URL` = `postgresql://...`
- Add `FRONTEND_URL` = `https://my-app.vercel.app`

### Using Them in Code

```python
# FastAPI (backend)
import os

FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    # ...
)
```

```javascript
// React (frontend)
const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000/api";
```

---

## 5. Database in Production

During development, SQLite is fine. In production, you'll typically use **PostgreSQL**.

Railway and Render both offer PostgreSQL databases:
1. Add a PostgreSQL plugin/addon to your project
2. It gives you a `DATABASE_URL` environment variable
3. Update your SQLAlchemy connection string to use it

```python
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./local.db")

# SQLAlchemy works with both SQLite and PostgreSQL!
engine = create_engine(DATABASE_URL)
```

---

## 6. The Deployment Workflow

```
Development:
1. Write code locally
2. Test with localhost
3. Push to GitHub

Deployment (happens automatically after push):
4. GitHub notifies Vercel/Railway
5. Vercel builds React app → deploys to CDN
6. Railway installs deps → starts FastAPI server

Result:
7. Frontend: https://my-app.vercel.app
8. Backend: https://my-api.railway.app
9. Users can access your app!
```

### Typical Architecture

```
┌──────────────┐     ┌───────────────┐     ┌──────────────┐
│   Vercel     │     │   Railway     │     │  PostgreSQL  │
│   (React)    │────►│   (FastAPI)   │────►│  (Database)  │
│              │     │               │     │              │
│ Static files │ API │ Python server │ SQL │ Hosted DB    │
│ CDN-hosted   │     │               │     │              │
└──────────────┘     └───────────────┘     └──────────────┘
     Free              Free/Paid              Free/Paid
```

---

## 7. Deployment Checklist

Before deploying, make sure:

### Frontend
- [ ] `npm run build` succeeds without errors
- [ ] API URL uses environment variable, not hardcoded localhost
- [ ] No `console.log` statements left in production code
- [ ] Error handling is in place for API failures

### Backend
- [ ] `requirements.txt` is up to date (`pip freeze > requirements.txt`)
- [ ] CORS allows the production frontend URL
- [ ] Sensitive data uses environment variables (not hardcoded)
- [ ] Database connection uses environment variable
- [ ] Server binds to `0.0.0.0` and uses `$PORT` variable
- [ ] `__pycache__` and `.env` are in `.gitignore`

---

## 8. Cost Summary

| Service | Free Tier | Good For |
|---------|-----------|----------|
| Vercel | Unlimited static sites | React frontend |
| Netlify | 100GB bandwidth/month | React frontend |
| Railway | $5 credit/month | FastAPI backend |
| Render | 750 hours/month | FastAPI backend |
| Supabase | 500MB database | PostgreSQL database |
| PlanetScale | 5GB database | MySQL database |

For learning and hobby projects, you can run a complete full-stack app for **free**.

---

## Key Takeaways

1. **Deploying** means putting your app on internet-connected servers so anyone can access it
2. **Frontend** (React) deploys to static hosting (Vercel, Netlify) -- it's just HTML/CSS/JS files
3. **Backend** (FastAPI) deploys to a server that runs Python (Railway, Render)
4. **Environment variables** store configuration that changes between development and production
5. **CORS** must be updated to allow the production frontend URL
6. **Database** should be PostgreSQL in production (SQLite is fine for development)
7. Most services offer **free tiers** that are plenty for learning and small projects
8. Push to GitHub, and these platforms can **auto-deploy** every time you push

---

## What's Next?

You now have the knowledge to build and deploy a complete full-stack application! The capstone project will guide you through building a Task Manager with React + FastAPI from scratch. Check the `capstone/` directory for the full project.
