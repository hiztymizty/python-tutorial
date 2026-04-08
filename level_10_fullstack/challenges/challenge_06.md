# Level 10 - Challenge 6: Set Up a React Project with Vite

## Task
Set up a real React development project on your computer using Vite, run it, and customize the default page. Follow each step below.

### Step 1: Create the Project
Open your terminal and run:
```bash
npm create vite@latest my-first-react-app -- --template react
```
This creates a new folder called `my-first-react-app` with a React project inside.

Then:
```bash
cd my-first-react-app
npm install
npm run dev
```
Open the URL shown in the terminal (usually `http://localhost:5173`). You should see the default Vite + React page.

### Step 2: Explore the Project Structure
Look at these files and understand what they do:
- `index.html` — the single HTML page; notice the `<div id="root">` and the `<script>` tag
- `src/main.jsx` — the entry point that renders your app into the root div
- `src/App.jsx` — the main component; this is where you will make changes
- `src/App.css` — styles for the App component

### Step 3: Modify App.jsx
Replace the contents of `src/App.jsx` with your own content. Create a personal profile page with:
1. Your name as a large heading
2. A short bio paragraph
3. A section titled "My Skills" with an unordered list of at least 4 skills
4. A section titled "My Favorite Links" with at least 3 clickable links (use `<a>` tags with `target="_blank"`)
5. A footer with the current year

### Step 4: Style It
Replace the contents of `src/App.css` with your own styles:
1. Center the content on the page with a max-width
2. Use a custom font (or a nice sans-serif fallback)
3. Style the skills list with a different bullet style or background
4. Style the links so they change color on hover
5. Add a background color to the page body (edit `src/index.css`)

## Hints
- If `npm` is not found, install Node.js from [https://nodejs.org](https://nodejs.org).
- The development server auto-refreshes when you save a file — just save and check the browser.
- In JSX, use `className` instead of `class` for CSS classes: `<div className="container">`.
- In JSX, all tags must be closed: `<img />`, `<br />`, `<hr />`.
- You can delete everything in `App.jsx` and start fresh — just keep the `export default` at the bottom.
- For links in JSX: `<a href="https://example.com" target="_blank" rel="noopener noreferrer">`.

## Starter Code
```javascript
// src/App.jsx
import "./App.css";

function App() {
  const name = "Your Name";
  const bio = "A short bio about yourself goes here.";
  const skills = ["Python", "JavaScript", "React", "FastAPI"];
  const links = [
    { title: "GitHub", url: "https://github.com" },
    { title: "MDN Web Docs", url: "https://developer.mozilla.org" },
    { title: "React Docs", url: "https://react.dev" },
  ];
  const year = new Date().getFullYear();

  return (
    <div className="profile">
      {/* TODO: Add your heading, bio, skills, links, and footer */}
    </div>
  );
}

export default App;
```

```css
/* src/App.css */

/* TODO: Add your styles here */
```

## Expected Result
A styled personal profile page in the browser with:
- A prominent heading with your name
- A bio paragraph
- A styled list of skills
- Clickable links that open in a new tab
- A footer with the year
- The page updates instantly when you save changes

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```javascript
// src/App.jsx
import "./App.css";

function App() {
  const name = "Alex Developer";
  const bio =
    "I'm a beginner full-stack developer learning Python, JavaScript, and React. " +
    "I love building things and solving problems with code.";
  const skills = ["Python", "JavaScript", "React", "FastAPI", "HTML & CSS", "Git"];
  const links = [
    { title: "GitHub", url: "https://github.com" },
    { title: "MDN Web Docs", url: "https://developer.mozilla.org" },
    { title: "React Docs", url: "https://react.dev" },
  ];
  const year = new Date().getFullYear();

  return (
    <div className="profile">
      <header>
        <h1>{name}</h1>
        <p className="bio">{bio}</p>
      </header>

      <section>
        <h2>My Skills</h2>
        <ul className="skills-list">
          {skills.map((skill, index) => (
            <li key={index}>{skill}</li>
          ))}
        </ul>
      </section>

      <section>
        <h2>My Favorite Links</h2>
        <ul className="links-list">
          {links.map((link, index) => (
            <li key={index}>
              <a href={link.url} target="_blank" rel="noopener noreferrer">
                {link.title}
              </a>
            </li>
          ))}
        </ul>
      </section>

      <footer>
        <p>&copy; {year} {name}. Built with React + Vite.</p>
      </footer>
    </div>
  );
}

export default App;
```

```css
/* src/App.css */

.profile {
  max-width: 600px;
  margin: 0 auto;
  padding: 40px 20px;
  font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
  color: #333;
}

header {
  text-align: center;
  margin-bottom: 32px;
}

header h1 {
  font-size: 2.5rem;
  color: #2c3e50;
  margin-bottom: 8px;
}

.bio {
  font-size: 1.1rem;
  color: #555;
  line-height: 1.6;
}

section {
  margin-bottom: 32px;
}

section h2 {
  font-size: 1.5rem;
  color: #2c3e50;
  border-bottom: 2px solid #4a90d9;
  padding-bottom: 8px;
  margin-bottom: 16px;
}

.skills-list {
  list-style: none;
  padding: 0;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.skills-list li {
  background-color: #e8f4fd;
  color: #2c3e50;
  padding: 8px 16px;
  border-radius: 20px;
  font-size: 0.95rem;
}

.links-list {
  list-style: none;
  padding: 0;
}

.links-list li {
  margin-bottom: 8px;
}

.links-list a {
  color: #4a90d9;
  text-decoration: none;
  font-size: 1.05rem;
}

.links-list a:hover {
  color: #2c3e50;
  text-decoration: underline;
}

footer {
  text-align: center;
  margin-top: 40px;
  padding-top: 16px;
  border-top: 1px solid #ddd;
  color: #888;
  font-size: 0.9rem;
}
```

```css
/* src/index.css — add this at the top of the existing file or replace it */

body {
  margin: 0;
  background-color: #fafbfc;
  min-height: 100vh;
}
```

### Explanation
- **Project setup:** `npm create vite@latest` scaffolds a project. The `--template react` flag tells Vite to set up a React project with JSX support. `npm install` downloads all dependencies into `node_modules`. `npm run dev` starts a local development server with hot module replacement (changes appear instantly).
- **`skills.map((skill, index) => <li key={index}>{skill}</li>)`** is how you render a list in React. `.map()` transforms each string in the `skills` array into an `<li>` element. The `key` prop is required by React to efficiently track which items change — we use the index here for simplicity.
- **`links.map()`** does the same for the links array, but each item is an object so we access `link.url` and `link.title`.
- **`className`** is used instead of `class` in JSX because `class` is a reserved word in JavaScript.
- **`target="_blank" rel="noopener noreferrer"`** opens links in a new tab. The `rel` attribute is a security best practice that prevents the opened page from accessing your page.
- **`&copy;`** renders the copyright symbol in JSX, just like in regular HTML.
- **CSS styling:** We use flexbox with `flex-wrap: wrap` and `gap` for the skills to create a tag-like layout. The `a:hover` selector changes link appearance when hovered. The `.profile` container is centered using `margin: 0 auto` with a `max-width`.
</details>
