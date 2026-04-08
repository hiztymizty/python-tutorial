# Level 10 - Challenge 3: Async/Await and Fetching Data

## Task
Complete the following 4 exercises to learn how JavaScript handles asynchronous operations. You will use the free JSONPlaceholder API (https://jsonplaceholder.typicode.com) for practice. Run these in the browser console or in a Node.js 18+ environment (which has a built-in `fetch`).

### Exercise 1: Your First Async Function
Write an `async` function called `fetchUser` that:
1. Fetches a single user from `https://jsonplaceholder.typicode.com/users/1`
2. Converts the response to JSON using `await response.json()`
3. Logs the user's name and email
4. Returns the user object

Call the function and use `.then()` to log "Done!" after it finishes.

### Exercise 2: Error Handling with try/catch
Modify `fetchUser` to accept a `userId` parameter. Wrap the fetch in a `try/catch` block:
- In the `try` block, fetch the user and check if the response is OK (`response.ok`). If not, throw a new Error with the status code.
- In the `catch` block, log the error message.
- Add a `finally` block that logs "Fetch attempt complete."

Test it with a valid ID (1) and an invalid ID (9999).

### Exercise 3: Fetch Multiple Resources with Promise.all
Write an `async` function called `fetchMultiple` that:
1. Uses `Promise.all()` to fetch three resources at the same time:
   - `https://jsonplaceholder.typicode.com/users/1`
   - `https://jsonplaceholder.typicode.com/posts/1`
   - `https://jsonplaceholder.typicode.com/todos/1`
2. Converts all three responses to JSON
3. Logs a summary: the user's name, the post's title, and whether the todo is completed

This is faster than fetching one at a time because all three requests happen in parallel.

### Exercise 4: Fetch a List and Transform It
Write an `async` function called `getCompletedTodos` that:
1. Fetches all todos from `https://jsonplaceholder.typicode.com/todos`
2. Filters to only completed todos (`completed === true`)
3. Maps them to just their titles
4. Logs how many completed todos there are and prints the first 5 titles

## Hints
- `async` goes before the function keyword: `async function name() {}` or `const name = async () => {}`.
- `await` pauses execution until a Promise resolves. It can only be used inside an `async` function.
- `fetch()` returns a Promise that resolves to a Response object. Call `.json()` on the response (which also returns a Promise) to parse the body.
- `response.ok` is `true` for status codes 200-299.
- `Promise.all([p1, p2, p3])` takes an array of Promises and returns a single Promise that resolves when all of them are done.
- If any Promise in `Promise.all` rejects, the entire thing rejects.

## Starter Code
```javascript
// Exercise 1: Basic async/await
async function fetchUser() {
  // TODO: fetch from the API
  // TODO: convert to JSON
  // TODO: log name and email
  // TODO: return the user
}

// TODO: Call fetchUser and chain .then() to log "Done!"

// Exercise 2: Error handling
async function fetchUserSafe(userId) {
  // TODO: try/catch/finally
}

// TODO: Test with valid and invalid IDs

// Exercise 3: Promise.all
async function fetchMultiple() {
  // TODO: fetch three resources in parallel
  // TODO: convert all to JSON
  // TODO: log summary
}

// Exercise 4: Fetch and transform a list
async function getCompletedTodos() {
  // TODO: fetch all todos
  // TODO: filter completed
  // TODO: map to titles
  // TODO: log count and first 5
}
```

## Expected Result
```
Exercise 1:
Name: Leanne Graham
Email: Sincere@april.biz
Done!

Exercise 2 (valid):
Name: Leanne Graham, Email: Sincere@april.biz
Fetch attempt complete.

Exercise 2 (invalid):
Error: Request failed with status 404
Fetch attempt complete.

Exercise 3:
User: Leanne Graham
Post: sunt aut facere repellat provident occaecati excepturi optio reprehenderit
Todo completed: false

Exercise 4:
Completed todos: 90
First 5 titles:
- delectus aut autem
- quis ut nam facilis et officia qui
- fugiat veniam minus
- et porro tempora
- laboriosam mollitia et enim quasi adipisci quia provident illum
```

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```javascript
// Exercise 1: Basic async/await
async function fetchUser() {
  const response = await fetch(
    "https://jsonplaceholder.typicode.com/users/1"
  );
  const user = await response.json();
  console.log("Name:", user.name);
  console.log("Email:", user.email);
  return user;
}

fetchUser().then(() => console.log("Done!"));

// Exercise 2: Error handling
async function fetchUserSafe(userId) {
  try {
    const response = await fetch(
      `https://jsonplaceholder.typicode.com/users/${userId}`
    );
    if (!response.ok) {
      throw new Error(`Request failed with status ${response.status}`);
    }
    const user = await response.json();
    console.log(`Name: ${user.name}, Email: ${user.email}`);
    return user;
  } catch (error) {
    console.log("Error:", error.message);
  } finally {
    console.log("Fetch attempt complete.");
  }
}

// Test with valid and invalid IDs
await fetchUserSafe(1);
await fetchUserSafe(9999);

// Exercise 3: Promise.all
async function fetchMultiple() {
  const [userRes, postRes, todoRes] = await Promise.all([
    fetch("https://jsonplaceholder.typicode.com/users/1"),
    fetch("https://jsonplaceholder.typicode.com/posts/1"),
    fetch("https://jsonplaceholder.typicode.com/todos/1"),
  ]);

  const [user, post, todo] = await Promise.all([
    userRes.json(),
    postRes.json(),
    todoRes.json(),
  ]);

  console.log("User:", user.name);
  console.log("Post:", post.title);
  console.log("Todo completed:", todo.completed);
}

await fetchMultiple();

// Exercise 4: Fetch and transform a list
async function getCompletedTodos() {
  const response = await fetch(
    "https://jsonplaceholder.typicode.com/todos"
  );
  const todos = await response.json();

  const completedTitles = todos
    .filter((todo) => todo.completed === true)
    .map((todo) => todo.title);

  console.log("Completed todos:", completedTitles.length);
  console.log("First 5 titles:");
  completedTitles.slice(0, 5).forEach((title) => {
    console.log(`- ${title}`);
  });
}

await getCompletedTodos();
```

### Explanation
- **Exercise 1:** We declare the function with `async`, which lets us use `await` inside it. `await fetch(...)` pauses until the HTTP request completes and gives us a Response object. `await response.json()` pauses again while the body is parsed into a JavaScript object. Since `fetchUser` is async, it returns a Promise, so we can chain `.then()` on the result.
- **Exercise 2:** `try/catch` is how you handle errors in async code. If anything inside `try` throws (either explicitly with `throw` or because a Promise rejects), execution jumps to the `catch` block. The `finally` block runs no matter what, whether the try succeeded or failed. We check `response.ok` because `fetch` does NOT throw on 404 errors — it only throws on network failures.
- **Exercise 3:** `Promise.all()` takes an array of Promises and waits for all of them to resolve. This is much faster than awaiting them one by one because the requests happen in parallel. We destructure the results array directly. We call `Promise.all` a second time to parse all three response bodies in parallel too.
- **Exercise 4:** This combines async/await with the array methods from Challenge 2. After fetching all 200 todos, we chain `.filter()` to keep only completed ones, then `.map()` to extract just the title strings. `.slice(0, 5)` gives us the first 5 elements without modifying the original array.
</details>
