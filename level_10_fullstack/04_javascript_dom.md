# Level 10 - Lesson 4: The DOM (Document Object Model)

> **Real-life analogy:** Imagine an HTML page is a family tree. The `<html>` tag is the grandparent, `<body>` is a parent, and all the `<div>`s, `<p>`s, and `<h1>`s inside are children. The DOM is JavaScript's way of seeing and manipulating this family tree. You can find any family member, change their name, give them new clothes (styles), or even add new family members.

## What You'll Learn
- What the DOM is and why it matters
- How to select (find) elements on a page
- How to modify elements (text, styles, classes)
- How to create new elements and add them to the page
- How to listen for events (clicks, typing, etc.)
- A brief practical example

**Important note:** In React, you almost NEVER touch the DOM directly. React manages the DOM for you. But understanding the DOM helps you understand what React is doing under the hood and why it exists.

---

## 1. What Is the DOM?

When a browser loads an HTML file, it creates an in-memory representation of the page as a **tree of objects**. This tree is called the DOM.

```
HTML File:
<!DOCTYPE html>
<html>
  <head>
    <title>My Page</title>
  </head>
  <body>
    <h1>Hello</h1>
    <p>Welcome to my site</p>
    <ul>
      <li>Item 1</li>
      <li>Item 2</li>
    </ul>
  </body>
</html>

DOM Tree:
document
  └── html
        ├── head
        │     └── title ("My Page")
        └── body
              ├── h1 ("Hello")
              ├── p ("Welcome to my site")
              └── ul
                    ├── li ("Item 1")
                    └── li ("Item 2")
```

Each "box" in this tree is called a **node**, and each HTML element is an **element node**. JavaScript can reach into this tree and change anything.

### Python Comparison

If you've used BeautifulSoup in Python, the DOM is similar:

```python
# Python (BeautifulSoup -- for scraping, not browser)
from bs4 import BeautifulSoup
soup = BeautifulSoup(html, "html.parser")
title = soup.find("h1").text
```

```javascript
// JavaScript (in the browser -- live, interactive!)
const title = document.querySelector("h1").textContent;
```

The difference: BeautifulSoup works on static HTML text. The DOM is a **live** object -- changes you make appear instantly on the page.

---

## 2. Selecting Elements

Before you can change something, you need to find it. JavaScript gives you several ways to select elements:

### `document.getElementById()` -- Find by ID

```html
<h1 id="main-title">Welcome!</h1>
```

```javascript
const title = document.getElementById("main-title");
console.log(title.textContent);  // "Welcome!"
```

### `document.querySelector()` -- Find by CSS Selector (Most Flexible)

Uses the same selectors as CSS. Returns the FIRST match.

```html
<div class="card">
    <h2 class="card-title">Card 1</h2>
    <p>Some text</p>
</div>
```

```javascript
// By tag name
const paragraph = document.querySelector("p");

// By class name
const card = document.querySelector(".card");

// By ID
const title = document.querySelector("#main-title");

// By attribute
const input = document.querySelector('input[type="email"]');

// Nested selectors
const cardTitle = document.querySelector(".card .card-title");
```

### `document.querySelectorAll()` -- Find ALL Matches

Returns a NodeList (similar to an array) of all matching elements.

```html
<ul>
    <li>Apple</li>
    <li>Banana</li>
    <li>Cherry</li>
</ul>
```

```javascript
const items = document.querySelectorAll("li");
console.log(items.length);  // 3

// Loop through them
items.forEach((item) => {
    console.log(item.textContent);
});
// "Apple"
// "Banana"
// "Cherry"
```

### Quick Reference

| Method | Returns | Use When |
|--------|---------|----------|
| `getElementById("id")` | One element | You know the exact ID |
| `querySelector(".class")` | First match | You want the first match of a CSS selector |
| `querySelectorAll("div")` | All matches | You want all matching elements |

---

## 3. Modifying Elements

Once you've selected an element, you can change it.

### Changing Text Content
```javascript
const title = document.querySelector("h1");

// Read the text
console.log(title.textContent);  // "Old Title"

// Change the text
title.textContent = "New Title!";
// The page updates instantly!
```

### Changing HTML Content
```javascript
const container = document.querySelector(".container");

// innerHTML lets you set HTML (use carefully -- security risk with user input!)
container.innerHTML = "<h2>New heading</h2><p>New paragraph</p>";
```

### Changing Styles
```javascript
const box = document.querySelector(".box");

// Individual properties (camelCase, not kebab-case!)
box.style.backgroundColor = "blue";     // CSS: background-color
box.style.fontSize = "24px";            // CSS: font-size
box.style.border = "2px solid red";
box.style.display = "none";             // Hides the element
```

### Changing CSS Classes (Preferred Over Inline Styles)
```javascript
const button = document.querySelector(".btn");

// Add a class
button.classList.add("active");

// Remove a class
button.classList.remove("active");

// Toggle a class (add if missing, remove if present)
button.classList.toggle("active");

// Check if element has a class
if (button.classList.contains("active")) {
    console.log("Button is active!");
}
```

### Changing Attributes
```javascript
const link = document.querySelector("a");

// Get an attribute
console.log(link.getAttribute("href"));

// Set an attribute
link.setAttribute("href", "https://example.com");

// Set directly (common attributes have properties)
link.href = "https://example.com";

const img = document.querySelector("img");
img.src = "new-image.jpg";
img.alt = "A description of the image";
```

---

## 4. Creating and Removing Elements

### Creating Elements
```javascript
// Step 1: Create the element
const newParagraph = document.createElement("p");

// Step 2: Add content to it
newParagraph.textContent = "This paragraph was created by JavaScript!";
newParagraph.classList.add("highlight");

// Step 3: Add it to the page
const container = document.querySelector(".container");
container.appendChild(newParagraph);
// The new <p> appears at the end of .container
```

### Inserting at Specific Positions
```javascript
const list = document.querySelector("ul");
const newItem = document.createElement("li");
newItem.textContent = "New Item";

// Insert at the beginning
list.prepend(newItem);

// Insert before a specific element
const secondItem = list.children[1];
list.insertBefore(newItem, secondItem);
```

### Removing Elements
```javascript
const item = document.querySelector(".unwanted");
item.remove();  // Gone from the page!

// Or remove a child from its parent
const list = document.querySelector("ul");
const firstItem = list.querySelector("li");
list.removeChild(firstItem);
```

---

## 5. Event Listeners -- Responding to User Actions

Events are things that happen on the page: clicks, key presses, form submissions, mouse movements, etc.

### Adding an Event Listener
```javascript
const button = document.querySelector("#myButton");

button.addEventListener("click", () => {
    console.log("Button was clicked!");
});
```

### Common Events

| Event | Triggers When |
|-------|--------------|
| `"click"` | Element is clicked |
| `"dblclick"` | Element is double-clicked |
| `"mouseover"` | Mouse hovers over element |
| `"mouseout"` | Mouse leaves element |
| `"keydown"` | A key is pressed |
| `"keyup"` | A key is released |
| `"submit"` | A form is submitted |
| `"change"` | Input value changes (on blur) |
| `"input"` | Input value changes (immediately) |
| `"load"` | Page finishes loading |

### The Event Object
```javascript
// The callback receives an "event" object with details
const button = document.querySelector("#myButton");

button.addEventListener("click", (event) => {
    console.log("Clicked element:", event.target);
    console.log("Mouse X:", event.clientX);
    console.log("Mouse Y:", event.clientY);
});

// Keyboard events
document.addEventListener("keydown", (event) => {
    console.log("Key pressed:", event.key);
    if (event.key === "Enter") {
        console.log("Enter was pressed!");
    }
});
```

### Preventing Default Behavior
```javascript
// Prevent a form from actually submitting (refreshing the page)
const form = document.querySelector("form");

form.addEventListener("submit", (event) => {
    event.preventDefault();  // Stop the default form submission!
    console.log("Form submitted via JavaScript!");
    // Handle the form data yourself...
});

// Prevent a link from navigating
const link = document.querySelector("a");
link.addEventListener("click", (event) => {
    event.preventDefault();
    console.log("Link clicked but page didn't navigate!");
});
```

---

## 6. Practical Example: Interactive Todo List (Vanilla JS)

Here's a complete example combining everything we've learned:

```html
<!DOCTYPE html>
<html>
<head>
    <title>Todo List</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 400px; margin: 50px auto; }
        .todo-item { display: flex; justify-content: space-between; padding: 8px;
                     border-bottom: 1px solid #ddd; }
        .completed { text-decoration: line-through; color: #888; }
        input[type="text"] { width: 70%; padding: 8px; }
        button { padding: 8px 16px; cursor: pointer; }
        .delete-btn { background: #ff4444; color: white; border: none; 
                      border-radius: 4px; cursor: pointer; }
    </style>
</head>
<body>
    <h1>My Todo List</h1>
    
    <form id="todo-form">
        <input type="text" id="todo-input" placeholder="Add a task..." required>
        <button type="submit">Add</button>
    </form>
    
    <div id="todo-list"></div>

    <script>
        // Get references to elements
        const form = document.getElementById("todo-form");
        const input = document.getElementById("todo-input");
        const todoList = document.getElementById("todo-list");

        // Handle form submission
        form.addEventListener("submit", (event) => {
            event.preventDefault();  // Don't refresh the page!
            
            const taskText = input.value.trim();
            if (taskText === "") return;
            
            // Create a new todo item
            const todoItem = document.createElement("div");
            todoItem.classList.add("todo-item");
            
            // Create the text span
            const textSpan = document.createElement("span");
            textSpan.textContent = taskText;
            
            // Click text to toggle completed
            textSpan.addEventListener("click", () => {
                textSpan.classList.toggle("completed");
            });
            
            // Create delete button
            const deleteBtn = document.createElement("button");
            deleteBtn.textContent = "Delete";
            deleteBtn.classList.add("delete-btn");
            deleteBtn.addEventListener("click", () => {
                todoItem.remove();
            });
            
            // Assemble and add to page
            todoItem.appendChild(textSpan);
            todoItem.appendChild(deleteBtn);
            todoList.appendChild(todoItem);
            
            // Clear the input
            input.value = "";
            input.focus();
        });
    </script>
</body>
</html>
```

### What Just Happened?

1. We selected the form, input, and list container with `getElementById`
2. We added a `submit` event listener to the form
3. `event.preventDefault()` stops the page from refreshing
4. We create new elements (`div`, `span`, `button`) with `createElement`
5. We add event listeners to the new elements (click to complete, click to delete)
6. We add everything to the page with `appendChild`

### Why This Matters for React

Look at how much code we wrote just for a simple todo list! We had to:
- Manually create every element
- Manually track what's on the page
- Manually add and remove elements
- Manually toggle classes

**React does all of this for you.** You just describe WHAT the page should look like, and React figures out HOW to update the DOM. That's why React was invented -- to make this kind of work much simpler.

---

## Key Takeaways

1. **The DOM** is the browser's tree representation of an HTML page -- JavaScript can read and modify it
2. **`querySelector()`** and **`querySelectorAll()`** find elements using CSS selectors
3. You can change **text**, **styles**, **classes**, and **attributes** of any element
4. **`createElement()`** and **`appendChild()`** let you build new elements in JavaScript
5. **Event listeners** respond to user actions (clicks, typing, form submissions)
6. **`event.preventDefault()`** stops default browser behavior (like form submission refreshing the page)
7. **Direct DOM manipulation is tedious** -- that's why React exists!

---

## Try It Yourself

1. Create an HTML file with a `<p id="message">` and a `<button>`. When the button is clicked, change the paragraph text
2. Create a button that toggles between "Light Mode" and "Dark Mode" by changing the `<body>` background color
3. Create an input field that displays what you're typing in real-time in a `<p>` tag below it
4. Build a simple counter: a number display and two buttons (+ and -)
