# Level 10 - Lesson 1: JavaScript Basics

> **Real-life analogy:** You already speak Python fluently. JavaScript is like learning Spanish
> when you already know French -- many concepts are similar, but the grammar and vocabulary
> are different. You won't start from zero; you'll translate what you already know.

## What You'll Learn
- What JavaScript is and why it matters
- Variables with `let` and `const`
- Data types: strings, numbers, booleans, null, undefined, arrays, objects
- Operators: arithmetic, comparison, logical
- Template literals (fancy string formatting)
- `console.log()` -- JavaScript's `print()`
- How JavaScript compares to Python

---

## What is JavaScript?

**JavaScript is the programming language of the web browser.**

Every website you've ever visited uses JavaScript. When you:
- Click a button and a menu appears? JavaScript.
- Fill out a form and it checks your input instantly? JavaScript.
- See a page update without reloading? JavaScript.

**Python** runs on your computer (or a server). **JavaScript** runs inside the web browser
(Chrome, Firefox, Safari, etc.). That's the key difference.

> JavaScript can ALSO run outside the browser using **Node.js** (which we'll install later),
> but its home turf is the browser.

### How to Run JavaScript

**Option 1: Browser Console (quickest for testing)**
1. Open Chrome (or any browser)
2. Press `F12` or `Ctrl+Shift+J` (Windows) / `Cmd+Option+J` (Mac)
3. Click the "Console" tab
4. Type JavaScript code and press Enter!

**Option 2: Node.js (like running Python from the terminal)**
1. Install Node.js from https://nodejs.org
2. Open a terminal
3. Type `node` and press Enter
4. Type JavaScript code!

**Option 3: In an HTML file**
```html
<!DOCTYPE html>
<html>
<head>
    <title>My First JS</title>
</head>
<body>
    <h1>Check the console!</h1>
    <script>
        console.log("Hello from JavaScript!");
    </script>
</body>
</html>
```

For now, use the **browser console** or **Node.js** to try out the examples below.

---

## Variables: `let` and `const`

In Python, you just write `name = "Alice"`. In JavaScript, you need a keyword first.

### `let` -- for variables that will change

```javascript
let score = 0;
score = 10;      // This is fine -- we can reassign
score = 25;      // Changed again -- no problem

let name = "Alice";
name = "Bob";    // Also fine
```

### `const` -- for variables that won't change

```javascript
const PI = 3.14159;
const APP_NAME = "TaskManager";

// PI = 3.0;  // ERROR! Cannot reassign a const
```

### What about `var`?

You might see `var` in older JavaScript code. **Don't use it.** It has confusing scoping
behavior. Always use `let` or `const`.

**Rule of thumb:** Use `const` by default. Switch to `let` only if you need to reassign.

### Python vs JavaScript: Variables

| Python | JavaScript | Notes |
|--------|-----------|-------|
| `name = "Alice"` | `let name = "Alice";` | JS needs `let`/`const` keyword |
| `PI = 3.14` | `const PI = 3.14;` | `const` prevents reassignment |
| No keyword needed | `let` or `const` required | JS is explicit about declaration |
| No semicolons | Semicolons optional but recommended | `;` at end of statements |

> **About semicolons:** JavaScript doesn't strictly require them (it adds them automatically),
> but most developers include them. We'll use them in this course for clarity.

---

## Data Types

JavaScript has these main data types. Most will feel familiar from Python.

### Strings

```javascript
const greeting = "Hello, World!";
const name = 'Alice';           // Single or double quotes both work
const message = `Hi, ${name}!`; // Backtick strings (template literals) -- more on this later

console.log(typeof greeting);   // "string"
```

### Numbers

JavaScript has ONE number type (unlike Python's `int` and `float`):

```javascript
const age = 25;           // Integer -- but JS just calls it "number"
const price = 19.99;      // Decimal -- also just "number"
const negative = -10;     // Negative number

console.log(typeof age);    // "number"
console.log(typeof price);  // "number"
```

### Booleans

```javascript
const isLoggedIn = true;
const hasPermission = false;

console.log(typeof isLoggedIn);  // "boolean"
```

### null and undefined

These are two separate things in JavaScript (Python only has `None`):

```javascript
let selectedItem = null;       // Explicitly set to "no value" (like Python's None)
let notYetAssigned;            // undefined -- declared but never given a value

console.log(selectedItem);     // null
console.log(notYetAssigned);   // undefined

console.log(typeof null);       // "object" (this is a known JS quirk/bug!)
console.log(typeof undefined);  // "undefined"
```

> **Think of it this way:**
> - `null` = "I deliberately set this to nothing" (an empty box)
> - `undefined` = "This was never set to anything" (no box at all)

### Arrays (like Python lists)

```javascript
const fruits = ["apple", "banana", "cherry"];
const numbers = [1, 2, 3, 4, 5];
const mixed = [1, "hello", true, null];  // Can mix types

// Accessing elements (0-indexed, just like Python)
console.log(fruits[0]);       // "apple"
console.log(fruits[2]);       // "cherry"

// Length
console.log(fruits.length);   // 3  (note: .length, not len())

// Adding to the end
fruits.push("date");          // Like Python's .append()
console.log(fruits);          // ["apple", "banana", "cherry", "date"]

// Removing from the end
const last = fruits.pop();    // Same as Python's .pop()
console.log(last);            // "date"

// Check if array includes a value
console.log(fruits.includes("banana"));  // true  (like Python's "in")
```

### Objects (like Python dictionaries)

```javascript
const person = {
    name: "Alice",
    age: 30,
    isStudent: false,
    hobbies: ["reading", "coding"]
};

// Accessing values -- TWO ways
console.log(person.name);        // "Alice"      (dot notation -- more common)
console.log(person["age"]);      // 30            (bracket notation -- like Python dicts)

// Modifying values
person.age = 31;
person.email = "alice@example.com";  // Add new property

// Nested access
console.log(person.hobbies[0]);  // "reading"
```

### Python vs JavaScript: Data Types

| Python | JavaScript | Example |
|--------|-----------|---------|
| `str` | `string` | `"hello"` |
| `int`, `float` | `number` | `42`, `3.14` |
| `bool` (`True`/`False`) | `boolean` (`true`/`false`) | Note: lowercase in JS! |
| `None` | `null` / `undefined` | JS has two "nothing" types |
| `list` | `Array` | `[1, 2, 3]` |
| `dict` | `Object` | `{key: "value"}` |
| `len(x)` | `x.length` | Length is a property, not a function |
| `x.append(y)` | `x.push(y)` | Adding to arrays |
| `"x" in list` | `list.includes("x")` | Checking membership |
| `type(x)` | `typeof x` | Checking types |

---

## Operators

### Arithmetic Operators

```javascript
console.log(10 + 3);    // 13    Addition
console.log(10 - 3);    // 7     Subtraction
console.log(10 * 3);    // 30    Multiplication
console.log(10 / 3);    // 3.333... Division (always returns decimal in JS)
console.log(10 % 3);    // 1     Modulo (remainder)
console.log(10 ** 3);   // 1000  Exponentiation (power)
```

> **Gotcha:** In Python, `10 / 3` gives `3.333...` and `10 // 3` gives `3` (integer division).
> JavaScript doesn't have `//`. To get integer division, use `Math.floor(10 / 3)`.

### Comparison Operators

```javascript
// Strict equality (USE THIS)
console.log(5 === 5);      // true
console.log(5 === "5");    // false  (different types!)
console.log(5 !== 3);      // true

// Loose equality (AVOID THIS)
console.log(5 == "5");     // true   (JS converts the string to number -- confusing!)
console.log(5 != "5");     // false

// Greater than, less than
console.log(5 > 3);        // true
console.log(5 < 3);        // false
console.log(5 >= 5);       // true
console.log(5 <= 4);       // false
```

> **IMPORTANT:** Always use `===` (triple equals) and `!==` in JavaScript.
> The double equals `==` does type coercion (automatic type conversion) and can lead
> to very confusing bugs. This is the #1 JavaScript gotcha for beginners.

### Logical Operators

```javascript
// AND (Python uses "and", JS uses "&&")
console.log(true && true);    // true
console.log(true && false);   // false

// OR (Python uses "or", JS uses "||")
console.log(true || false);   // true
console.log(false || false);  // false

// NOT (Python uses "not", JS uses "!")
console.log(!true);           // false
console.log(!false);          // true

// Practical example
const age = 25;
const hasID = true;

if (age >= 18 && hasID) {
    console.log("Access granted");
}
```

### Python vs JavaScript: Operators

| Python | JavaScript | Notes |
|--------|-----------|-------|
| `==` | `===` | Strict equality (use this!) |
| `!=` | `!==` | Strict inequality |
| `and` | `&&` | Logical AND |
| `or` | `\|\|` | Logical OR |
| `not` | `!` | Logical NOT |
| `//` | `Math.floor(a/b)` | Integer division |
| `**` | `**` | Same! |

---

## Template Literals (Backtick Strings)

This is JavaScript's version of Python's f-strings. You'll use these ALL the time.

```javascript
const name = "Alice";
const age = 30;

// Old way (string concatenation -- clunky)
console.log("Hello, " + name + "! You are " + age + " years old.");

// New way (template literals -- use backticks `)
console.log(`Hello, ${name}! You are ${age} years old.`);

// You can put ANY expression inside ${}
console.log(`Next year you'll be ${age + 1}`);
console.log(`Is adult: ${age >= 18}`);
console.log(`Name uppercased: ${name.toUpperCase()}`);

// Multi-line strings (no need for triple quotes like Python)
const html = `
    <div>
        <h1>${name}</h1>
        <p>Age: ${age}</p>
    </div>
`;
```

### Python vs JavaScript: String Formatting

| Python | JavaScript |
|--------|-----------|
| `f"Hello, {name}!"` | `` `Hello, ${name}!` `` |
| Uses `f` prefix + `{}` | Uses backticks + `${}` |
| `"""multi line"""` | `` `multi line` `` |

---

## console.log() -- JavaScript's print()

```javascript
// Basic printing
console.log("Hello, World!");

// Multiple values
console.log("Name:", "Alice", "Age:", 30);

// Useful for debugging
const items = ["apple", "banana"];
console.log("Items:", items);
console.log("Count:", items.length);

// Other console methods
console.warn("This is a warning");    // Yellow warning in browser
console.error("This is an error");     // Red error in browser
console.table([                        // Pretty table in browser!
    { name: "Alice", age: 30 },
    { name: "Bob", age: 25 }
]);
```

---

## Control Flow: if/else, loops

These work almost exactly like Python, but with different syntax.

### if/else

```javascript
// JavaScript uses curly braces {} and parentheses ()
const temperature = 75;

if (temperature > 90) {
    console.log("It's hot!");
} else if (temperature > 70) {
    console.log("It's nice!");
} else {
    console.log("It's cold!");
}
```

Compare with Python:
```python
# Python uses colons and indentation
temperature = 75

if temperature > 90:
    print("It's hot!")
elif temperature > 70:
    print("It's nice!")
else:
    print("It's cold!")
```

> **Key differences:** JS uses `() {} else if` where Python uses `: indentation elif`

### Ternary Operator (Inline if/else)

```javascript
const age = 20;
const status = age >= 18 ? "adult" : "minor";
console.log(status);  // "adult"

// Python equivalent:
// status = "adult" if age >= 18 else "minor"
```

### for Loop

```javascript
// Classic for loop (no Python equivalent)
for (let i = 0; i < 5; i++) {
    console.log(i);  // 0, 1, 2, 3, 4
}

// for...of loop (like Python's for...in)
const fruits = ["apple", "banana", "cherry"];
for (const fruit of fruits) {
    console.log(fruit);
}
// Python: for fruit in fruits:

// for...in loop (iterates over object KEYS -- different from Python!)
const person = { name: "Alice", age: 30 };
for (const key in person) {
    console.log(`${key}: ${person[key]}`);
}
// name: Alice
// age: 30
```

### while Loop

```javascript
let count = 0;
while (count < 5) {
    console.log(count);
    count++;   // count++ is shorthand for count = count + 1
}
```

> **JavaScript shorthand:** `count++` (increment by 1), `count--` (decrement by 1).
> Python doesn't have these; you'd write `count += 1`.

---

## Truthy and Falsy Values

In Python, things like `0`, `""`, `[]`, `None` are "falsy". JavaScript is similar but with
some surprises:

```javascript
// Falsy values in JavaScript (these evaluate to false):
// false, 0, "" (empty string), null, undefined, NaN

if ("") {
    console.log("This won't run");
}

if ("hello") {
    console.log("This WILL run -- non-empty string is truthy");
}

if (0) {
    console.log("This won't run");
}

if (42) {
    console.log("This WILL run -- non-zero number is truthy");
}

// GOTCHA: Empty array [] is TRUTHY in JavaScript!
if ([]) {
    console.log("This WILL run!");  // Unlike Python where [] is falsy!
}
```

> **Watch out:** In Python, `[]` (empty list) is falsy. In JavaScript, `[]` (empty array)
> is **truthy**. To check for an empty array in JS, use `array.length === 0`.

---

## Quick Reference: Python to JavaScript Cheat Sheet

```
PYTHON                          JAVASCRIPT
─────────────────────────────── ──────────────────────────────
name = "Alice"                  let name = "Alice";
                                const name = "Alice";

print("Hello")                  console.log("Hello");

f"Hello {name}"                 `Hello ${name}`

# comment                       // comment

True / False                    true / false

None                            null / undefined

if x > 5:                       if (x > 5) {
    print("big")                    console.log("big");
elif x > 0:                     } else if (x > 0) {
    print("small")                  console.log("small");
else:                           } else {
    print("zero")                   console.log("zero");
                                }

for item in list:               for (const item of list) {
    print(item)                     console.log(item);
                                }

for i in range(5):              for (let i = 0; i < 5; i++) {
    print(i)                        console.log(i);
                                }

while x > 0:                    while (x > 0) {
    x -= 1                         x--;
                                }

len(my_list)                    myList.length

my_list.append(x)              myList.push(x)

"x" in my_list                  myList.includes("x")

type(x)                         typeof x

x == y                          x === y

x != y                          x !== y

and / or / not                  && / || / !
```

---

## What Just Happened?

You just learned the fundamentals of JavaScript! Here's what you now know:
- How to declare variables with `let` (mutable) and `const` (immutable)
- All the basic data types (strings, numbers, booleans, null, undefined, arrays, objects)
- How to use operators (math, comparison, logic)
- Template literals for string formatting
- Control flow (if/else, loops)
- How JavaScript compares to Python at every step

## Key Takeaways

1. **JavaScript is the language of the web browser** -- it makes websites interactive
2. **Use `const` by default**, `let` when you need to reassign, **never `var`**
3. **Always use `===`** for comparison (triple equals), never `==`
4. **Template literals** use backticks and `${}` (like Python f-strings)
5. **Semicolons** at the end of statements are recommended
6. **Curly braces `{}`** replace Python's indentation for blocks
7. **Parentheses `()`** are required around conditions in `if`, `while`, `for`

## Try It Yourself

1. Open your browser console (F12 > Console) and create variables for your name, age, and
   a list of your favorite foods. Print them all using template literals.
2. Write a for loop that prints numbers 1 through 10, but only the even ones.
3. Create an object representing a book (title, author, pages, isRead) and print each property.
4. Head to `challenges/challenge_01.md` for more exercises!
