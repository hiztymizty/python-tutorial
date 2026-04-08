# Level 10 - Challenge 2: Functions and Array Methods

## Task
Complete the following 6 exercises to master JavaScript functions and the most important array methods. Run each in the browser console or Node.js.

### Exercise 1: Regular Functions vs Arrow Functions
Write a function `greet(name)` two ways:
1. As a traditional `function` declaration that returns `"Hello, [name]!"`
2. As an arrow function called `greetArrow` that does the same thing

Call both and log the results.

### Exercise 2: Array .map()
Given the array `const prices = [10, 20, 35, 50, 5]`, use `.map()` to create a new array `withTax` where each price is increased by 10% (multiplied by 1.1). Log both arrays.

### Exercise 3: Array .filter()
Given the array `const ages = [12, 25, 8, 34, 17, 42, 15, 19]`, use `.filter()` to create:
1. `adults` — only ages 18 and above
2. `teens` — ages between 13 and 17 (inclusive)

Log both arrays.

### Exercise 4: Array .find() and .findIndex()
Given this array:
```javascript
const users = [
  { id: 1, name: "Alice", role: "admin" },
  { id: 2, name: "Bob", role: "user" },
  { id: 3, name: "Charlie", role: "user" },
  { id: 4, name: "Diana", role: "moderator" },
];
```
- Use `.find()` to get the first user with the role `"user"`.
- Use `.findIndex()` to get the index of the user named `"Diana"`.

### Exercise 5: Array .reduce()
Given `const numbers = [3, 7, 2, 9, 1, 4]`:
1. Use `.reduce()` to calculate the sum of all numbers.
2. Use `.reduce()` to find the maximum value.

### Exercise 6: Destructuring
Given this object and array:
```javascript
const person = { firstName: "Ada", lastName: "Lovelace", age: 36, job: "Programmer" };
const rgb = [255, 128, 0];
```
1. Use object destructuring to extract `firstName` and `job` into their own variables.
2. Use array destructuring to extract the three values into variables `red`, `green`, `blue`.
3. Use object destructuring with renaming to extract `firstName` as `first` and `lastName` as `last`.
4. Use the spread operator (`...`) to create a copy of `person` with the `age` changed to 37.

## Hints
- Arrow function shorthand: `const fn = (x) => x * 2;` — if the body is a single expression, you can skip the curly braces and `return`.
- `.map()` returns a new array of the same length with each element transformed.
- `.filter()` returns a new array with only elements that pass the test (return `true`).
- `.find()` returns the first element that passes the test, or `undefined`.
- `.reduce()` takes a callback `(accumulator, currentValue) => ...` and an initial value.
- Destructuring renaming: `const { firstName: first } = person;` creates a variable called `first`.

## Starter Code
```javascript
// Exercise 1: Functions
// TODO: Write greet as a function declaration
// TODO: Write greetArrow as an arrow function

// Exercise 2: .map()
const prices = [10, 20, 35, 50, 5];
// TODO: Create withTax using .map()

// Exercise 3: .filter()
const ages = [12, 25, 8, 34, 17, 42, 15, 19];
// TODO: Create adults and teens using .filter()

// Exercise 4: .find() and .findIndex()
const users = [
  { id: 1, name: "Alice", role: "admin" },
  { id: 2, name: "Bob", role: "user" },
  { id: 3, name: "Charlie", role: "user" },
  { id: 4, name: "Diana", role: "moderator" },
];
// TODO: Find the first user with role "user"
// TODO: Find the index of Diana

// Exercise 5: .reduce()
const numbers = [3, 7, 2, 9, 1, 4];
// TODO: Calculate sum
// TODO: Find max

// Exercise 6: Destructuring
const person = { firstName: "Ada", lastName: "Lovelace", age: 36, job: "Programmer" };
const rgb = [255, 128, 0];
// TODO: Object destructuring
// TODO: Array destructuring
// TODO: Destructuring with renaming
// TODO: Spread operator copy with change
```

## Expected Result
```
Hello, Alice!
Hello, Alice!
[10, 20, 35, 50, 5]
[11, 22, 38.5, 55, 5.5]
Adults: [25, 34, 42, 19]
Teens: [17, 15]
First regular user: { id: 2, name: "Bob", role: "user" }
Diana is at index: 3
Sum: 26
Max: 9
Ada Programmer
red=255 green=128 blue=0
first=Ada last=Lovelace
Updated person: { firstName: "Ada", lastName: "Lovelace", age: 37, job: "Programmer" }
```

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```javascript
// Exercise 1: Functions
function greet(name) {
  return `Hello, ${name}!`;
}

const greetArrow = (name) => `Hello, ${name}!`;

console.log(greet("Alice"));
console.log(greetArrow("Alice"));

// Exercise 2: .map()
const prices = [10, 20, 35, 50, 5];
const withTax = prices.map((price) => price * 1.1);
console.log(prices);
console.log(withTax);

// Exercise 3: .filter()
const ages = [12, 25, 8, 34, 17, 42, 15, 19];
const adults = ages.filter((age) => age >= 18);
const teens = ages.filter((age) => age >= 13 && age <= 17);
console.log("Adults:", adults);
console.log("Teens:", teens);

// Exercise 4: .find() and .findIndex()
const users = [
  { id: 1, name: "Alice", role: "admin" },
  { id: 2, name: "Bob", role: "user" },
  { id: 3, name: "Charlie", role: "user" },
  { id: 4, name: "Diana", role: "moderator" },
];

const firstUser = users.find((user) => user.role === "user");
console.log("First regular user:", firstUser);

const dianaIndex = users.findIndex((user) => user.name === "Diana");
console.log("Diana is at index:", dianaIndex);

// Exercise 5: .reduce()
const numbers = [3, 7, 2, 9, 1, 4];
const sum = numbers.reduce((acc, num) => acc + num, 0);
console.log("Sum:", sum);

const max = numbers.reduce((acc, num) => (num > acc ? num : acc), numbers[0]);
console.log("Max:", max);

// Exercise 6: Destructuring
const person = {
  firstName: "Ada",
  lastName: "Lovelace",
  age: 36,
  job: "Programmer",
};
const rgb = [255, 128, 0];

// Object destructuring
const { firstName, job } = person;
console.log(firstName, job);

// Array destructuring
const [red, green, blue] = rgb;
console.log(`red=${red} green=${green} blue=${blue}`);

// Destructuring with renaming
const { firstName: first, lastName: last } = person;
console.log(`first=${first} last=${last}`);

// Spread operator — copy with override
const updatedPerson = { ...person, age: 37 };
console.log("Updated person:", updatedPerson);
```

### Explanation
- **Exercise 1:** A traditional function uses the `function` keyword. An arrow function uses `=>`. When the body is a single expression, arrow functions can skip braces and `return` — the expression is returned implicitly. Both styles are common in modern JavaScript.
- **Exercise 2:** `.map()` calls the provided function on every element and collects the return values into a new array. The original array is unchanged (`.map()` is non-mutating). Here each price is multiplied by 1.1 to add 10% tax.
- **Exercise 3:** `.filter()` calls the function on every element and keeps only those where the function returns `true`. We use two separate `.filter()` calls to get adults (>= 18) and teens (13-17).
- **Exercise 4:** `.find()` is like `.filter()` but returns only the first match (not an array). `.findIndex()` returns the index of the first match, or -1 if nothing is found. These are great for searching arrays of objects.
- **Exercise 5:** `.reduce()` "reduces" an array down to a single value. It takes a callback with two arguments: the accumulator (running result) and the current element. The second argument to `.reduce()` is the initial value of the accumulator. For sum, we start at 0 and keep adding. For max, we start with the first element and keep the larger of the two.
- **Exercise 6:** Destructuring lets you "unpack" values from objects and arrays into separate variables. With objects you match by property name; with arrays you match by position. The rename syntax `{ firstName: first }` means "take the `firstName` property and call it `first`." The spread operator `...` copies all properties, and listing a property after it overrides just that one.
</details>
