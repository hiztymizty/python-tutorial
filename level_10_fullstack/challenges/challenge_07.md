# Level 10 - Challenge 7: Components with Props

## Task
Build a reusable `UserCard` component that displays user information passed in as props. Then render multiple cards with different data in a parent component.

### Requirements
1. Create a `UserCard` component that accepts three props:
   - `name` (string) — the user's name
   - `role` (string) — the user's job title
   - `avatarUrl` (string) — a URL for the user's avatar image
2. Give `role` a default value of `"Team Member"` in case it is not provided.
3. The `UserCard` should display:
   - The avatar as a circular image (64x64 pixels)
   - The name as a bold heading
   - The role in lighter/smaller text below the name
4. Style each card with a border, padding, and a subtle shadow.
5. In your `App` component, create an array of at least 3 user objects and use `.map()` to render a `UserCard` for each one.
6. Also render one `UserCard` without a `role` prop to verify the default value works.

Use placeholder avatars from `https://i.pravatar.cc/150?img=1` (change the number for different faces).

## Hints
- Default prop values can be set with destructuring defaults: `function UserCard({ name, role = "Team Member" })`.
- To make an image circular, use `borderRadius: "50%"` in your style.
- When rendering a list with `.map()`, every element needs a unique `key` prop.
- You can store your user data as an array of objects, then map over it.

## Starter Code
```javascript
// UserCard.jsx

function UserCard({ name, role, avatarUrl }) {
  // TODO: Set a default value for role
  // TODO: Create card styles
  // TODO: Return JSX with avatar image, name, and role

  return (
    <div>
      <p>UserCard placeholder</p>
    </div>
  );
}

export default UserCard;
```

```javascript
// App.jsx
import UserCard from "./UserCard";

function App() {
  // TODO: Create an array of user objects
  // TODO: Render UserCards using .map()
  // TODO: Render one UserCard without a role prop

  return (
    <div style={{ padding: "40px", fontFamily: "Arial, sans-serif" }}>
      <h1>Our Team</h1>
      {/* TODO: Render cards here */}
    </div>
  );
}

export default App;
```

## Expected Result
The page should show 4 cards. Three with specific roles and one showing the default "Team Member" role:

```
Our Team

┌──────────────────────────────────┐
│  [avatar]  Alice Johnson         │
│            Lead Developer        │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│  [avatar]  Bob Smith             │
│            UX Designer           │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│  [avatar]  Charlie Davis         │
│            Backend Engineer      │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│  [avatar]  Diana Prince          │
│            Team Member           │  <-- default role
└──────────────────────────────────┘
```

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```javascript
// UserCard.jsx

function UserCard({ name, role = "Team Member", avatarUrl }) {
  const cardStyle = {
    display: "flex",
    alignItems: "center",
    gap: "16px",
    padding: "16px 20px",
    border: "1px solid #e0e0e0",
    borderRadius: "12px",
    marginBottom: "12px",
    maxWidth: "400px",
    backgroundColor: "#fff",
    boxShadow: "0 2px 4px rgba(0, 0, 0, 0.08)",
  };

  const avatarStyle = {
    width: "64px",
    height: "64px",
    borderRadius: "50%",
    objectFit: "cover",
  };

  const nameStyle = {
    margin: "0 0 4px 0",
    fontSize: "1.1rem",
    color: "#2c3e50",
  };

  const roleStyle = {
    margin: 0,
    fontSize: "0.9rem",
    color: "#888",
  };

  return (
    <div style={cardStyle}>
      <img src={avatarUrl} alt={`${name}'s avatar`} style={avatarStyle} />
      <div>
        <h3 style={nameStyle}>{name}</h3>
        <p style={roleStyle}>{role}</p>
      </div>
    </div>
  );
}

export default UserCard;
```

```javascript
// App.jsx
import UserCard from "./UserCard";

function App() {
  const users = [
    {
      id: 1,
      name: "Alice Johnson",
      role: "Lead Developer",
      avatarUrl: "https://i.pravatar.cc/150?img=1",
    },
    {
      id: 2,
      name: "Bob Smith",
      role: "UX Designer",
      avatarUrl: "https://i.pravatar.cc/150?img=3",
    },
    {
      id: 3,
      name: "Charlie Davis",
      role: "Backend Engineer",
      avatarUrl: "https://i.pravatar.cc/150?img=5",
    },
  ];

  return (
    <div style={{ padding: "40px", fontFamily: "Arial, sans-serif" }}>
      <h1>Our Team</h1>

      {users.map((user) => (
        <UserCard
          key={user.id}
          name={user.name}
          role={user.role}
          avatarUrl={user.avatarUrl}
        />
      ))}

      {/* This card has no role prop, so it will show the default */}
      <UserCard
        name="Diana Prince"
        avatarUrl="https://i.pravatar.cc/150?img=9"
      />
    </div>
  );
}

export default App;
```

### Explanation
- **`function UserCard({ name, role = "Team Member", avatarUrl })`** uses destructuring with a default value. If no `role` prop is passed, it defaults to `"Team Member"`. This is the standard way to handle optional props in React.
- **`const cardStyle = { display: "flex", ... }`** creates a flexbox layout so the avatar and text sit side by side. `alignItems: "center"` vertically centers them. `gap: "16px"` adds space between the image and the text.
- **`borderRadius: "50%"`** on the image makes it a perfect circle (only works when width and height are equal). `objectFit: "cover"` ensures the image fills the circle without stretching.
- **`alt={`${name}'s avatar`}`** provides accessible alt text for the image. Screen readers use this to describe the image.
- **`users.map((user) => <UserCard key={user.id} ... />)`** renders one card per user. The `key={user.id}` prop helps React identify which items changed when the list updates. Always use a stable, unique identifier as the key (like an id), not the array index.
- **`<UserCard name="Diana Prince" avatarUrl="..." />`** is rendered without a `role` prop. Since we set `role = "Team Member"` as the default, Diana's card shows "Team Member" automatically.
- **Props flow one direction:** from parent (App) to child (UserCard). The parent owns the data; the child just receives and displays it. This "top-down" data flow is a core principle of React.
</details>
