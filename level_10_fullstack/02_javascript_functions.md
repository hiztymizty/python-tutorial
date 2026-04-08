# Level 10 - Lesson 2: JavaScript Functions and Modern Syntax

> **Real-life analogy:** A function is like a recipe card. You write the instructions once ("How to Make Pancakes"), and then you can follow that recipe any time you want. You can also customize it -- "make pancakes, but add blueberries" (that's a parameter!).

## What You'll Learn
- How to write functions in JavaScript (two main ways)
- Arrow functions -- the modern, shorter syntax
- Parameters and return values
- Powerful array methods: `.map()`, `.filter()`, `.forEach()`, `.find()`, `.reduce()`
- Destructuring -- unpacking values from objects and arrays
- The spread operator `...`
- How each concept compares to Python

---

## 1. Function Declarations

In Python, you define a function with `def`. In JavaScript, you use the `function` keyword:

### Python
```python
def greet(name):
    return f"Hello, {name}!"

message = greet("Alice")
print(message)  # Hello, Alice!
```

### JavaScript
```javascript
function greet(name) {
    return `Hello, ${name}!`;
}

let message = greet("Alice");
console.log(message);  // Hello, Alice!
```

### What Just Happened?
- `function greet(name)` -- declares a function called `greet` that takes one parameter `name`
- Curly braces `{ }` define the function body (Python uses indentation instead)
- `return` works the same way -- it sends a value back to the caller
- Template literals `` `Hello, ${name}!` `` are JavaScript's version of Python's f-strings

### Functions Without Return Values
```javascript
function sayHello() {
    console.log("Hello, world!");
    // No return statement -- returns undefined (like Python's None)
}

sayHello();  // prints: Hello, world!
```

---

## 2. Arrow Functions -- The Modern Way

Arrow functions are a shorter way to write functions. They were introduced in ES6 (2015) and are now the most common style in modern JavaScript, especially in React.

### Basic Arrow Function
```javascript
// Regular function
function add(a, b) {
    return a + b;
}

// Arrow function (same thing, shorter)
const add = (a, b) => {
    return a + b;
};

// Even shorter! If the body is ONE expression, you can skip { } and return
const add = (a, b) => a + b;
```

### Python Comparison
```python
# Python lambda (limited to one expression)
add = lambda a, b: a + b

# Python regular function
def add(a, b):
    return a + b
```

**Key difference:** JavaScript arrow functions can have full bodies with multiple lines. Python lambdas are limited to a single expression.

### Arrow Function Rules

```javascript
// One parameter -- parentheses optional
const double = x => x * 2;
const double = (x) => x * 2;  // Also fine, many people prefer this

// No parameters -- parentheses required
const sayHi = () => "Hi!";

// Multiple parameters -- parentheses required
const add = (a, b) => a + b;

// Multiple lines -- need { } and explicit return
const calculate = (a, b) => {
    let sum = a + b;
    let product = a * b;
    return { sum, product };  // Returning an object
};
```

### When to Use Which?

| Style | When to Use |
|-------|-------------|
| `function name()` | Top-level functions, when you need `this` binding |
| `const name = () =>` | Callbacks, React components, most modern code |

In React, you'll use arrow functions about 90% of the time.

---

## 3. Parameters and Return Values

### Default Parameters
```javascript
// JavaScript
function greet(name = "stranger") {
    return `Hello, ${name}!`;
}

console.log(greet());         // Hello, stranger!
console.log(greet("Alice"));  // Hello, Alice!
```

```python
# Python equivalent
def greet(name="stranger"):
    return f"Hello, {name}!"
```

### Rest Parameters (Like Python's *args)
```javascript
// JavaScript -- collects remaining args into an array
function sum(...numbers) {
    let total = 0;
    for (let num of numbers) {
        total += num;
    }
    return total;
}

console.log(sum(1, 2, 3));     // 6
console.log(sum(1, 2, 3, 4));  // 10
```

```python
# Python equivalent
def sum_all(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total
```

### Returning Multiple Values
JavaScript doesn't have Python's tuple return, but you can return an object or array:

```javascript
// Return an object
function getUser() {
    return { name: "Alice", age: 30 };
}

// Return an array
function getCoordinates() {
    return [40.7128, -74.0060];
}
```

---

## 4. Array Methods -- The Power Tools

This is where JavaScript really shines. These methods let you transform data without writing loops. They're used CONSTANTLY in React.

> **Analogy:** Imagine you have a conveyor belt of items (an array). Array methods are like different machines you attach to the belt:
> - `.map()` -- a machine that transforms each item
> - `.filter()` -- a machine that removes items that don't match
> - `.find()` -- a worker who grabs the first matching item
> - `.forEach()` -- a worker who does something with each item but doesn't change the belt
> - `.reduce()` -- a machine that combines all items into one thing

### `.forEach()` -- Do Something With Each Item

```javascript
const fruits = ["apple", "banana", "cherry"];

// JavaScript forEach
fruits.forEach((fruit) => {
    console.log(fruit.toUpperCase());
});
// APPLE
// BANANA
// CHERRY
```

```python
# Python equivalent
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit.upper())
```

**Note:** `.forEach()` doesn't return anything. It just does something for each item.

### `.map()` -- Transform Every Item (Returns New Array)

This is the MOST important array method for React. You'll use it to turn data into UI elements.

```javascript
const numbers = [1, 2, 3, 4, 5];

// Double every number
const doubled = numbers.map((num) => num * 2);
console.log(doubled);  // [2, 4, 6, 8, 10]

// Original array is unchanged!
console.log(numbers);  // [1, 2, 3, 4, 5]
```

```python
# Python equivalent
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda num: num * 2, numbers))
# Or with list comprehension (more Pythonic)
doubled = [num * 2 for num in numbers]
```

#### Real-World Example: Formatting User Names
```javascript
const users = [
    { firstName: "Alice", lastName: "Smith" },
    { firstName: "Bob", lastName: "Jones" },
    { firstName: "Charlie", lastName: "Brown" }
];

const fullNames = users.map((user) => `${user.firstName} ${user.lastName}`);
console.log(fullNames);  // ["Alice Smith", "Bob Jones", "Charlie Brown"]
```

### `.filter()` -- Keep Only Items That Match

```javascript
const numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

// Keep only even numbers
const evens = numbers.filter((num) => num % 2 === 0);
console.log(evens);  // [2, 4, 6, 8, 10]

// Keep numbers greater than 5
const big = numbers.filter((num) => num > 5);
console.log(big);  // [6, 7, 8, 9, 10]
```

```python
# Python equivalent
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda num: num % 2 == 0, numbers))
# Or with list comprehension
evens = [num for num in numbers if num % 2 == 0]
```

#### Real-World Example: Filtering Products
```javascript
const products = [
    { name: "Laptop", price: 999, inStock: true },
    { name: "Phone", price: 699, inStock: false },
    { name: "Tablet", price: 499, inStock: true },
    { name: "Watch", price: 299, inStock: true }
];

// Get only in-stock products
const available = products.filter((product) => product.inStock);
console.log(available);
// [{ name: "Laptop", ... }, { name: "Tablet", ... }, { name: "Watch", ... }]

// Get affordable in-stock products (chaining!)
const affordable = products
    .filter((product) => product.inStock)
    .filter((product) => product.price < 500);
console.log(affordable);
// [{ name: "Tablet", ... }, { name: "Watch", ... }]
```

### `.find()` -- Get the First Match

```javascript
const users = [
    { id: 1, name: "Alice" },
    { id: 2, name: "Bob" },
    { id: 3, name: "Charlie" }
];

const bob = users.find((user) => user.name === "Bob");
console.log(bob);  // { id: 2, name: "Bob" }

// If nothing matches, returns undefined
const dave = users.find((user) => user.name === "Dave");
console.log(dave);  // undefined
```

```python
# Python equivalent
bob = next((user for user in users if user["name"] == "Bob"), None)
```

### `.reduce()` -- Combine Everything Into One Value

This is the most powerful (and trickiest) array method. It takes all items and "reduces" them to a single value.

> **Analogy:** Imagine a snowball rolling downhill. It starts small (the initial value), and as it passes each item, it picks something up and gets bigger. The final snowball is your result.

```javascript
const numbers = [1, 2, 3, 4, 5];

// Sum all numbers
const total = numbers.reduce((accumulator, currentNumber) => {
    return accumulator + currentNumber;
}, 0);  // 0 is the starting value

console.log(total);  // 15

// Step by step:
// Start: accumulator = 0
// Item 1: accumulator = 0 + 1 = 1
// Item 2: accumulator = 1 + 2 = 3
// Item 3: accumulator = 3 + 3 = 6
// Item 4: accumulator = 6 + 4 = 10
// Item 5: accumulator = 10 + 5 = 15
```

```python
# Python equivalent
from functools import reduce
numbers = [1, 2, 3, 4, 5]
total = reduce(lambda acc, num: acc + num, numbers, 0)
# Or simply: total = sum(numbers)
```

#### Real-World Example: Shopping Cart Total
```javascript
const cart = [
    { item: "Shirt", price: 25, quantity: 2 },
    { item: "Pants", price: 45, quantity: 1 },
    { item: "Socks", price: 10, quantity: 3 }
];

const total = cart.reduce((sum, product) => {
    return sum + (product.price * product.quantity);
}, 0);

console.log(total);  // 25*2 + 45*1 + 10*3 = 50 + 45 + 30 = 125
```

### Chaining Methods Together

One of the most powerful patterns -- chain methods like a pipeline:

```javascript
const students = [
    { name: "Alice", grade: 92 },
    { name: "Bob", grade: 78 },
    { name: "Charlie", grade: 95 },
    { name: "Diana", grade: 67 },
    { name: "Eve", grade: 88 }
];

// Get names of students with grade >= 85, sorted
const honorRoll = students
    .filter((student) => student.grade >= 85)      // Keep high grades
    .map((student) => student.name)                 // Extract names
    .sort();                                        // Sort alphabetically

console.log(honorRoll);  // ["Alice", "Charlie", "Eve"]
```

```python
# Python equivalent
honor_roll = sorted([s["name"] for s in students if s["grade"] >= 85])
```

---

## 5. Object Destructuring

Destructuring lets you "unpack" values from objects and arrays into separate variables. It's like opening a package and taking out what you need.

### Object Destructuring

```javascript
// Without destructuring
const user = { name: "Alice", age: 30, email: "alice@example.com" };
const name = user.name;
const age = user.age;
const email = user.email;

// With destructuring (same result, much cleaner!)
const { name, age, email } = user;

console.log(name);   // "Alice"
console.log(age);    // 30
console.log(email);  // "alice@example.com"
```

```python
# Python doesn't have exact object destructuring, but you can do:
user = {"name": "Alice", "age": 30, "email": "alice@example.com"}
name = user["name"]
age = user["age"]
email = user["email"]

# Python 3.10+ with match/case is the closest thing
```

### Destructuring with Renaming
```javascript
const user = { name: "Alice", age: 30 };

// Rename while destructuring
const { name: userName, age: userAge } = user;

console.log(userName);  // "Alice"
console.log(userAge);   // 30
```

### Destructuring with Default Values
```javascript
const user = { name: "Alice" };

const { name, age = 25 } = user;  // age defaults to 25 if missing

console.log(name);  // "Alice"
console.log(age);   // 25
```

### Destructuring in Function Parameters

This is EXTREMELY common in React (for props):

```javascript
// Without destructuring
function displayUser(user) {
    console.log(`${user.name} is ${user.age} years old`);
}

// With destructuring in the parameter
function displayUser({ name, age }) {
    console.log(`${name} is ${age} years old`);
}

displayUser({ name: "Alice", age: 30 });  // Alice is 30 years old
```

### Nested Destructuring
```javascript
const user = {
    name: "Alice",
    address: {
        city: "New York",
        zip: "10001"
    }
};

const { name, address: { city, zip } } = user;

console.log(name);  // "Alice"
console.log(city);  // "New York"
console.log(zip);   // "10001"
```

---

## 6. Array Destructuring

```javascript
// Without destructuring
const colors = ["red", "green", "blue"];
const first = colors[0];
const second = colors[1];
const third = colors[2];

// With destructuring
const [first, second, third] = colors;

console.log(first);   // "red"
console.log(second);  // "green"
console.log(third);   // "blue"
```

```python
# Python equivalent (Python has had this forever!)
colors = ["red", "green", "blue"]
first, second, third = colors
```

### Skipping Values
```javascript
const [first, , third] = ["red", "green", "blue"];
console.log(first);  // "red"
console.log(third);  // "blue"
// We skipped "green"!
```

### Swapping Variables
```javascript
let a = 1;
let b = 2;
[a, b] = [b, a];
console.log(a);  // 2
console.log(b);  // 1
```

```python
# Python equivalent
a, b = b, a  # Python makes this even simpler!
```

### Why This Matters for React

React's `useState` uses array destructuring:

```javascript
// This is array destructuring!
const [count, setCount] = useState(0);
//     ^^^^^  ^^^^^^^^
//     value  function to update it

// Without destructuring, it would be:
const stateArray = useState(0);
const count = stateArray[0];
const setCount = stateArray[1];
// Much worse!
```

---

## 7. The Spread Operator `...`

The spread operator "spreads" an array or object into individual pieces. Think of it as "unpacking" a suitcase.

### Spread with Arrays

```javascript
// Copying an array
const original = [1, 2, 3];
const copy = [...original];
console.log(copy);  // [1, 2, 3]

// Combining arrays
const arr1 = [1, 2, 3];
const arr2 = [4, 5, 6];
const combined = [...arr1, ...arr2];
console.log(combined);  // [1, 2, 3, 4, 5, 6]

// Adding items
const fruits = ["apple", "banana"];
const moreFruits = [...fruits, "cherry", "date"];
console.log(moreFruits);  // ["apple", "banana", "cherry", "date"]
```

```python
# Python equivalents
original = [1, 2, 3]
copy = [*original]       # or original.copy()
combined = [*arr1, *arr2] # or arr1 + arr2
```

### Spread with Objects

```javascript
// Copying an object
const user = { name: "Alice", age: 30 };
const userCopy = { ...user };

// Merging objects
const defaults = { theme: "light", language: "en" };
const preferences = { theme: "dark" };
const settings = { ...defaults, ...preferences };
console.log(settings);  // { theme: "dark", language: "en" }
// "dark" overwrites "light" because it comes last

// Adding/overriding properties
const updatedUser = { ...user, age: 31, email: "alice@example.com" };
console.log(updatedUser);
// { name: "Alice", age: 31, email: "alice@example.com" }
```

```python
# Python equivalents
user = {"name": "Alice", "age": 30}
user_copy = {**user}
settings = {**defaults, **preferences}
updated_user = {**user, "age": 31, "email": "alice@example.com"}
```

### Why Spread Matters in React

In React, you should NEVER directly modify state. Spread creates copies:

```javascript
// BAD -- mutating state directly
tasks.push(newTask);

// GOOD -- creating a new array with spread
const updatedTasks = [...tasks, newTask];
```

---

## Quick Reference Table: Python vs JavaScript

| Concept | Python | JavaScript |
|---------|--------|------------|
| Define function | `def greet(name):` | `function greet(name) { }` |
| Arrow/Lambda | `lambda x: x * 2` | `(x) => x * 2` |
| Default params | `def f(x=5):` | `function f(x = 5) { }` |
| Rest args | `def f(*args):` | `function f(...args) { }` |
| Map | `list(map(fn, arr))` | `arr.map(fn)` |
| Filter | `list(filter(fn, arr))` | `arr.filter(fn)` |
| Find | `next(x for x in arr if ...)` | `arr.find(fn)` |
| Reduce | `functools.reduce(fn, arr)` | `arr.reduce(fn, init)` |
| Unpack object | `name = d["name"]` | `const { name } = obj` |
| Unpack array | `a, b, c = lst` | `const [a, b, c] = arr` |
| Spread/Unpack | `[*a, *b]` / `{**a, **b}` | `[...a, ...b]` / `{...a, ...b}` |

---

## Key Takeaways

1. **Arrow functions** `() => {}` are the modern way to write functions in JavaScript -- you'll see them everywhere in React
2. **Array methods** (`.map()`, `.filter()`, `.find()`, `.reduce()`) replace most for-loops and are essential for React
3. **Destructuring** lets you unpack objects `{ name }` and arrays `[a, b]` cleanly -- React uses this heavily
4. **Spread operator** `...` copies and merges arrays/objects without mutating the original -- critical for React state management
5. Most of these concepts have Python equivalents, but the syntax is different

---

## Try It Yourself

1. Write an arrow function `multiply` that takes two numbers and returns their product
2. Given `const numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`, use `.filter()` to get odd numbers, then `.map()` to square them
3. Use destructuring to extract `name` and `age` from `{ name: "Bob", age: 25, city: "NYC" }`
4. Use the spread operator to merge `{ a: 1, b: 2 }` and `{ b: 3, c: 4 }` -- what value does `b` have?
5. Use `.reduce()` to find the longest string in `["cat", "elephant", "dog", "hippopotamus"]`
