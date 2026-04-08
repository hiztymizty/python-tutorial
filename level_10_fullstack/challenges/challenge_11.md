# Level 10 - Challenge 11: Fetch and Display Data with Search

## Task
Build a component that fetches posts from an API, displays them as styled cards, and lets the user filter them with a search input. This combines everything you have learned: `useState`, `useEffect`, fetch, controlled inputs, and conditional rendering.

### Requirements
1. Fetch all posts from `https://jsonplaceholder.typicode.com/posts` on mount.
2. Display each post as a card with:
   - The post title (bolded)
   - The post body text
3. Add a search/filter input at the top. As the user types, filter the displayed posts to only those whose title includes the search text (case-insensitive).
4. Show a "Loading..." state while fetching.
5. Show an error message if the fetch fails.
6. Show a count of how many posts are currently displayed (e.g., "Showing 12 of 100 posts").

## Hints
- Filter posts with: `posts.filter(post => post.title.toLowerCase().includes(searchTerm.toLowerCase()))`.
- Do not filter the original state array — filter it during render and store the result in a regular variable (not state). The search term in state is enough.
- The JSONPlaceholder `/posts` endpoint returns 100 posts.
- Use `useEffect` with an empty `[]` dependency array for the fetch.

## Starter Code
```javascript
// PostList.jsx
import { useState, useEffect } from "react";

function PostList() {
  // TODO: State for posts, loading, error, and searchTerm

  // TODO: useEffect to fetch posts

  // TODO: Filter posts based on searchTerm

  return (
    <div>
      <h2>Blog Posts</h2>
      {/* TODO: Search input */}
      {/* TODO: Post count */}
      {/* TODO: Loading / Error / Post cards */}
    </div>
  );
}

export default PostList;
```

## Expected Result
```
Blog Posts

Search: [__________________________]

Showing 100 of 100 posts

┌──────────────────────────────────────────────┐
│  sunt aut facere repellat provident           │
│  occaecati excepturi optio reprehenderit      │
│                                               │
│  quia et suscipit suscipit recusandae         │
│  consequuntur expedita et cum reprehenderit   │
│  molestiae ut ut quas totam nostrum...        │
└──────────────────────────────────────────────┘

┌──────────────────────────────────────────────┐
│  qui est esse                                 │
│                                               │
│  est rerum tempore vitae sequi sint           │
│  nihil reprehenderit dolor beatae ea...       │
└──────────────────────────────────────────────┘

  ... more cards
```

After typing "qui" in the search box:
```
Showing 7 of 100 posts
```
(Only posts with "qui" in the title are displayed.)

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```javascript
// PostList.jsx
import { useState, useEffect } from "react";

function PostList() {
  const [posts, setPosts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [searchTerm, setSearchTerm] = useState("");

  useEffect(() => {
    async function fetchPosts() {
      try {
        const response = await fetch(
          "https://jsonplaceholder.typicode.com/posts"
        );
        if (!response.ok) {
          throw new Error(`HTTP error! Status: ${response.status}`);
        }
        const data = await response.json();
        setPosts(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    fetchPosts();
  }, []);

  // Filter posts based on search term (computed during render, not stored in state)
  const filteredPosts = posts.filter((post) =>
    post.title.toLowerCase().includes(searchTerm.toLowerCase())
  );

  const containerStyle = {
    maxWidth: "700px",
    margin: "0 auto",
    padding: "20px",
    fontFamily: "Arial, sans-serif",
  };

  const searchInputStyle = {
    width: "100%",
    padding: "12px 16px",
    fontSize: "1rem",
    border: "1px solid #ccc",
    borderRadius: "8px",
    marginBottom: "16px",
    boxSizing: "border-box",
  };

  const countStyle = {
    color: "#888",
    marginBottom: "16px",
    fontSize: "0.95rem",
  };

  const cardStyle = {
    border: "1px solid #e0e0e0",
    borderRadius: "10px",
    padding: "20px",
    marginBottom: "12px",
    backgroundColor: "#fff",
    boxShadow: "0 1px 3px rgba(0,0,0,0.06)",
  };

  const titleStyle = {
    margin: "0 0 8px 0",
    fontSize: "1.1rem",
    color: "#2c3e50",
    textTransform: "capitalize",
  };

  const bodyStyle = {
    margin: 0,
    color: "#555",
    lineHeight: "1.5",
    fontSize: "0.95rem",
  };

  const errorStyle = {
    color: "#e74c3c",
    backgroundColor: "#fdeaea",
    padding: "12px 16px",
    borderRadius: "8px",
    border: "1px solid #e74c3c",
  };

  if (loading) {
    return (
      <div style={containerStyle}>
        <h2>Blog Posts</h2>
        <p style={{ color: "#888", fontSize: "1.1rem" }}>Loading...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div style={containerStyle}>
        <h2>Blog Posts</h2>
        <p style={errorStyle}>Error: {error}</p>
      </div>
    );
  }

  return (
    <div style={containerStyle}>
      <h2>Blog Posts</h2>

      <input
        type="text"
        placeholder="Search posts by title..."
        value={searchTerm}
        onChange={(e) => setSearchTerm(e.target.value)}
        style={searchInputStyle}
      />

      <p style={countStyle}>
        Showing {filteredPosts.length} of {posts.length} posts
      </p>

      {filteredPosts.length === 0 ? (
        <p style={{ color: "#888" }}>No posts match your search.</p>
      ) : (
        filteredPosts.map((post) => (
          <div key={post.id} style={cardStyle}>
            <h3 style={titleStyle}>{post.title}</h3>
            <p style={bodyStyle}>{post.body}</p>
          </div>
        ))
      )}
    </div>
  );
}

export default PostList;
```

```javascript
// App.jsx
import PostList from "./PostList";

function App() {
  return (
    <div style={{ backgroundColor: "#fafbfc", minHeight: "100vh" }}>
      <PostList />
    </div>
  );
}

export default App;
```

### Explanation
- **State design:** We have 4 pieces of state: `posts` (the full list from the API), `loading`, `error`, and `searchTerm`. The filtered list is NOT stored in state because it can be computed from `posts` and `searchTerm`. This is an important React principle: avoid storing derived data in state.
- **`const filteredPosts = posts.filter(...)`** runs on every render. When `searchTerm` changes (the user types), React re-renders the component, this line runs again with the new search term, and the filtered list updates automatically. There is no need for a second `useEffect` or a separate piece of state.
- **`.toLowerCase().includes()`** makes the search case-insensitive. Both the post title and the search term are converted to lowercase before comparing.
- **`filteredPosts.length` vs `posts.length`** shows the user exactly how many results match their search out of the total. This is a small detail that makes the UI feel polished and responsive.
- **`{filteredPosts.length === 0 ? <p>No posts...</p> : filteredPosts.map(...)}`** uses a ternary to show a "no results" message when the search matches nothing. Without this, the user would see an empty page with no explanation.
- **`textTransform: "capitalize"`** in the title style makes each word start with a capital letter. The JSONPlaceholder data is all lowercase, so this makes it look better.
- **Separation of concerns:** The fetch logic runs once on mount and populates the full `posts` array. The search input only controls what is displayed, not what is fetched. If you wanted to search on the server instead, you would put `searchTerm` in the dependency array of `useEffect` and add it as a query parameter to the URL.
</details>
