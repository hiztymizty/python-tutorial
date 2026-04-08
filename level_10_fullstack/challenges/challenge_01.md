# Level 10 - Challenge 1: JavaScript Basics

## Task
Complete the following 6 exercises to practice JavaScript fundamentals. Run each exercise in your browser console (press F12 to open DevTools, then click the Console tab) or in a Node.js REPL (type `node` in your terminal).

### Exercise 1: Variables with let and const
Declare a `const` called `APP_NAME` set to `"TaskMaster"`. Declare a `let` called `userCount` set to `0`. Then reassign `userCount` to `5`. Print both values with `console.log()`.

### Exercise 2: Data Types
Create one variable of each type and log them along with their type using `typeof`:
- A string: your name
- A number: your age
- A boolean: whether you like coffee
- An array: three favorite foods
- An object: with keys `city` and `country`
- null
- undefined

### Exercise 3: Template Literals
Using template literals (backtick strings with `${}`), create a variable `greeting` that says:
`"Hello, my name is [name] and I am [age] years old. I live in [city], [country]."`
Use the variables from Exercise 2 to fill in the blanks.

### Exercise 4: Arithmetic Operators
Given `let a = 17` and `let b = 5`, calculate and log:
- The sum, difference, product, and quotient
- The remainder when `a` is divided by `b`
- `a` raised to the power of `b`

### Exercise 5: Comparison Operators
Given `let x = "5"` and `let y = 5`, log the result of:
- `x == y` (loose equality)
- `x === y` (strict equality)
- `x != y`
- `x !== y`
- `y > 3`
- `y >= 5`

Then write a comment explaining why `==` and `===` give different results.

### Exercise 6: Putting It Together
Create an object called `product` with properties `name` (string), `price` (number), and `inStock` (boolean). Using a template literal, log a sentence like:
`"The Widget costs $9.99 and is currently available."`
where "available" or "out of stock" depends on the `inStock` value. Use a ternary operator: `condition ? "yes" : "no"`.

## Hints
- `const` cannot be reassigned after declaration; `let` can be reassigned.
- Template literals use backticks: `` `Hello ${variable}` ``
- `typeof null` returns `"object"` — this is a well-known JavaScript quirk.
- The exponentiation operator is `**` (e.g., `2 ** 3` is 8).
- The ternary operator is a shortcut for if/else: `condition ? valueIfTrue : valueIfFalse`.

## Starter Code
```javascript
// Exercise 1: Variables
// TODO: Declare APP_NAME with const
// TODO: Declare userCount with let, set to 0
// TODO: Reassign userCount to 5
// TODO: Log both

// Exercise 2: Data Types
// TODO: Create variables of each type
// TODO: Log each with typeof

// Exercise 3: Template Literals
// TODO: Build a greeting string with template literals

// Exercise 4: Arithmetic
let a = 17;
let b = 5;
// TODO: Calculate and log sum, difference, product, quotient, remainder, power

// Exercise 5: Comparisons
let x = "5";
let y = 5;
// TODO: Log all comparisons

// Exercise 6: Product summary
// TODO: Create product object
// TODO: Log summary with ternary
```

## Expected Result
```
TaskMaster
5
Alice string
30 number
true boolean
["pizza", "sushi", "tacos"] object
{ city: "Paris", country: "France" } object
null object
undefined undefined
Hello, my name is Alice and I am 30 years old. I live in Paris, France.
22
12
85
3.4
2
1419857
true
false
false
true
true
true
The Widget costs $9.99 and is currently available.
```
(Your actual values will differ based on what you chose.)

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```javascript
// Exercise 1: Variables
const APP_NAME = "TaskMaster";
let userCount = 0;
userCount = 5;
console.log(APP_NAME);
console.log(userCount);

// Exercise 2: Data Types
const myName = "Alice";
const myAge = 30;
const likesCoffee = true;
const favFoods = ["pizza", "sushi", "tacos"];
const location = { city: "Paris", country: "France" };
const emptyValue = null;
let notAssigned;

console.log(myName, typeof myName);
console.log(myAge, typeof myAge);
console.log(likesCoffee, typeof likesCoffee);
console.log(favFoods, typeof favFoods);
console.log(location, typeof location);
console.log(emptyValue, typeof emptyValue);
console.log(notAssigned, typeof notAssigned);

// Exercise 3: Template Literals
const greeting = `Hello, my name is ${myName} and I am ${myAge} years old. I live in ${location.city}, ${location.country}.`;
console.log(greeting);

// Exercise 4: Arithmetic
let a = 17;
let b = 5;
console.log(a + b);   // 22
console.log(a - b);   // 12
console.log(a * b);   // 85
console.log(a / b);   // 3.4
console.log(a % b);   // 2  (remainder)
console.log(a ** b);  // 1419857  (17 to the power of 5)

// Exercise 5: Comparisons
let x = "5";
let y = 5;
console.log(x == y);   // true  — loose equality converts types
console.log(x === y);  // false — strict equality checks type too
console.log(x != y);   // false
console.log(x !== y);  // true
console.log(y > 3);    // true
console.log(y >= 5);   // true
// == converts the string "5" to the number 5 before comparing,
// so "5" == 5 is true. === does NOT convert types, and since
// a string is not a number, "5" === 5 is false.

// Exercise 6: Product summary
const product = {
  name: "Widget",
  price: 9.99,
  inStock: true,
};

const availability = product.inStock ? "available" : "out of stock";
console.log(
  `The ${product.name} costs $${product.price} and is currently ${availability}.`
);
```

### Explanation
- **Exercise 1:** `const` creates a variable that cannot be reassigned. `let` creates a variable that can be reassigned. We used `const` for the app name (it never changes) and `let` for the user count (it changes).
- **Exercise 2:** JavaScript has several data types. `typeof` returns a string telling you the type. Note that `typeof null` returns `"object"` (a historic bug in JavaScript) and arrays also show as `"object"` since arrays are technically objects.
- **Exercise 3:** Template literals use backticks instead of quotes. Inside them, `${}` lets you embed any JavaScript expression. We access object properties with dot notation: `location.city`.
- **Exercise 4:** Standard math operators work as expected. `%` gives the remainder (modulo), and `**` is exponentiation (like Python's `**`).
- **Exercise 5:** `==` (loose equality) converts types before comparing, so the string `"5"` becomes the number `5`. `===` (strict equality) does not convert types, so a string is never equal to a number. Best practice: always use `===`.
- **Exercise 6:** The ternary operator `condition ? a : b` returns `a` if the condition is truthy, `b` if falsy. We used it inside a template literal to produce a dynamic sentence.
</details>
