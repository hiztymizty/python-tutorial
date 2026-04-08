# Level 10 - Challenge 4: DOM Manipulation

## Task
Complete the following 4 exercises to learn how JavaScript interacts with HTML pages. For these exercises, you will create an HTML file and open it in your browser.

### Setup
Create a file called `dom_practice.html` with the starter code below, then open it in your browser. You will write your JavaScript inside the `<script>` tag.

### Exercise 1: Select and Modify Elements
Using JavaScript:
1. Select the `<h1>` element and change its text to `"DOM Manipulation Practice"`.
2. Select the paragraph with id `"intro"` and change its text to `"I just changed this with JavaScript!"`.
3. Change the background color of the `<h1>` to `"lightblue"`.

### Exercise 2: Create and Append Elements
Using JavaScript:
1. Create a new `<ul>` element.
2. Create 3 `<li>` elements with the text "Item 1", "Item 2", and "Item 3".
3. Append all 3 `<li>` elements to the `<ul>`.
4. Append the `<ul>` to the `<div>` with id `"content"`.

### Exercise 3: Event Listeners
Using JavaScript:
1. Select the button with id `"myButton"`.
2. Add a `click` event listener that changes the button text to `"Clicked!"` and changes its background color to `"lightgreen"`.
3. Add a second button dynamically (create it with JavaScript), give it the text `"Hover me"`, and add a `mouseenter` event listener that changes its text to `"Hello!"` and a `mouseleave` listener that changes it back to `"Hover me"`.

### Exercise 4: Build a Simple Todo Adder
Using JavaScript:
1. Select the input with id `"todoInput"` and the button with id `"addTodo"`.
2. When the button is clicked, read the value from the input, create a new `<li>` with that text, and append it to the `<ul>` with id `"todoList"`.
3. After adding, clear the input field.
4. If the input is empty, do not add anything (just return).

## Hints
- `document.getElementById("myId")` selects an element by its id.
- `document.querySelector("h1")` selects the first element matching a CSS selector.
- `element.textContent = "new text"` changes the text inside an element.
- `element.style.backgroundColor = "red"` changes a CSS property via JavaScript.
- `document.createElement("div")` creates a new element (not yet on the page).
- `parentElement.appendChild(childElement)` adds a child element to a parent.
- `element.addEventListener("click", function() { ... })` listens for events.
- `inputElement.value` gets or sets the current value of an input field.

## Starter Code
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>DOM Practice</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      max-width: 600px;
      margin: 40px auto;
      padding: 0 20px;
    }
    button {
      padding: 8px 16px;
      cursor: pointer;
      margin: 4px;
    }
    input {
      padding: 8px;
      margin: 4px;
    }
    #todoList li {
      padding: 4px 0;
    }
  </style>
</head>
<body>

  <h1>Original Title</h1>
  <p id="intro">This paragraph will be changed.</p>

  <div id="content">
    <h2>Dynamic Content Area</h2>
  </div>

  <hr />

  <h2>Event Listeners</h2>
  <button id="myButton">Click me</button>

  <hr />

  <h2>Mini Todo</h2>
  <input id="todoInput" type="text" placeholder="Enter a todo..." />
  <button id="addTodo">Add</button>
  <ul id="todoList"></ul>

  <script>
    // ============================================
    // Exercise 1: Select and Modify Elements
    // ============================================
    // TODO: Select the h1 and change its text
    // TODO: Select #intro and change its text
    // TODO: Change h1 background color

    // ============================================
    // Exercise 2: Create and Append Elements
    // ============================================
    // TODO: Create a <ul> with 3 <li> children
    // TODO: Append to #content

    // ============================================
    // Exercise 3: Event Listeners
    // ============================================
    // TODO: Add click listener to #myButton
    // TODO: Create a "Hover me" button with listeners

    // ============================================
    // Exercise 4: Mini Todo Adder
    // ============================================
    // TODO: On button click, read input and add <li> to #todoList
  </script>

</body>
</html>
```

## Expected Result
When you open the file in your browser:
- The `<h1>` should say "DOM Manipulation Practice" with a light blue background.
- The intro paragraph should say "I just changed this with JavaScript!".
- A bulleted list with "Item 1", "Item 2", "Item 3" should appear under "Dynamic Content Area".
- Clicking the "Click me" button changes it to "Clicked!" with a green background.
- A "Hover me" button appears that changes text on hover.
- Typing in the input and clicking "Add" adds items to the todo list.

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>DOM Practice</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      max-width: 600px;
      margin: 40px auto;
      padding: 0 20px;
    }
    button {
      padding: 8px 16px;
      cursor: pointer;
      margin: 4px;
    }
    input {
      padding: 8px;
      margin: 4px;
    }
    #todoList li {
      padding: 4px 0;
    }
  </style>
</head>
<body>

  <h1>Original Title</h1>
  <p id="intro">This paragraph will be changed.</p>

  <div id="content">
    <h2>Dynamic Content Area</h2>
  </div>

  <hr />

  <h2>Event Listeners</h2>
  <button id="myButton">Click me</button>

  <hr />

  <h2>Mini Todo</h2>
  <input id="todoInput" type="text" placeholder="Enter a todo..." />
  <button id="addTodo">Add</button>
  <ul id="todoList"></ul>

  <script>
    // ============================================
    // Exercise 1: Select and Modify Elements
    // ============================================
    const h1 = document.querySelector("h1");
    h1.textContent = "DOM Manipulation Practice";
    h1.style.backgroundColor = "lightblue";

    const intro = document.getElementById("intro");
    intro.textContent = "I just changed this with JavaScript!";

    // ============================================
    // Exercise 2: Create and Append Elements
    // ============================================
    const ul = document.createElement("ul");

    for (let i = 1; i <= 3; i++) {
      const li = document.createElement("li");
      li.textContent = `Item ${i}`;
      ul.appendChild(li);
    }

    const content = document.getElementById("content");
    content.appendChild(ul);

    // ============================================
    // Exercise 3: Event Listeners
    // ============================================
    const myButton = document.getElementById("myButton");
    myButton.addEventListener("click", () => {
      myButton.textContent = "Clicked!";
      myButton.style.backgroundColor = "lightgreen";
    });

    // Create a hover button dynamically
    const hoverButton = document.createElement("button");
    hoverButton.textContent = "Hover me";
    myButton.parentElement.appendChild(hoverButton);

    hoverButton.addEventListener("mouseenter", () => {
      hoverButton.textContent = "Hello!";
    });

    hoverButton.addEventListener("mouseleave", () => {
      hoverButton.textContent = "Hover me";
    });

    // ============================================
    // Exercise 4: Mini Todo Adder
    // ============================================
    const todoInput = document.getElementById("todoInput");
    const addTodoBtn = document.getElementById("addTodo");
    const todoList = document.getElementById("todoList");

    addTodoBtn.addEventListener("click", () => {
      const text = todoInput.value.trim();
      if (text === "") return;

      const li = document.createElement("li");
      li.textContent = text;
      todoList.appendChild(li);

      todoInput.value = "";
    });
  </script>

</body>
</html>
```

### Explanation
- **Exercise 1:** `document.querySelector("h1")` selects the first `<h1>` on the page. `document.getElementById("intro")` selects the element with `id="intro"`. We change text with `.textContent` and CSS properties via `.style.propertyName`. Note that CSS property names use camelCase in JavaScript: `background-color` becomes `backgroundColor`.
- **Exercise 2:** `document.createElement("ul")` creates a `<ul>` element in memory (not yet visible on the page). We loop 3 times, creating an `<li>` each time and appending it to the `<ul>`. Finally, we append the completed `<ul>` to the `#content` div, which makes it visible on the page.
- **Exercise 3:** `.addEventListener("click", callback)` runs the callback function every time the element is clicked. We use arrow functions for conciseness. For the hover button, we create it with `createElement`, set its text, append it to the page, then add two listeners: `mouseenter` (fires when the mouse enters the element) and `mouseleave` (fires when it leaves).
- **Exercise 4:** We read the input value with `todoInput.value`. `.trim()` removes whitespace from both ends so that spaces-only input is treated as empty. If the input is empty, `return` exits the function early. After adding the `<li>`, we clear the input by setting `.value` to an empty string. This is the core pattern of many interactive web apps: read user input, create elements, update the DOM.
</details>
