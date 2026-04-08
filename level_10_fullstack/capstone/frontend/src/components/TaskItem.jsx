/**
 * TaskItem.jsx -- Single Task Display Component
 * ================================================
 *
 * This component displays one individual task. It shows:
 *   - A checkbox to toggle the task's completed status
 *   - The task title (with strikethrough if completed)
 *   - The task description (if one exists)
 *   - The creation date
 *   - A delete button
 *
 * Visual states:
 *   - Active (not completed): Normal text, white background
 *   - Completed: Strikethrough title, muted colors, slight opacity
 *
 * Props (passed from TaskList):
 *   - task: The task object with all its data (id, title, description, etc.)
 *   - onToggleComplete: Callback to toggle the task's completed status
 *   - onDelete: Callback to delete the task
 *
 * Component pattern:
 *   This is a "presentational" component -- it receives data and callbacks
 *   via props and doesn't manage its own API calls. The parent (TaskList)
 *   handles all the API communication. This separation makes the code
 *   easier to understand, test, and reuse.
 */

// ============================================================
// Styles
// ============================================================

// Style for the task card container.
// We use a function here because the style changes based on whether
// the task is completed or not.
const cardStyle = (completed) => ({
  backgroundColor: completed ? '#f5f5f5' : '#ffffff',
  padding: '16px 20px',
  borderRadius: '12px',
  marginBottom: '12px',
  display: 'flex',          // Flexbox: arrange items in a row
  alignItems: 'flex-start', // Align items to the top
  gap: '14px',              // Space between checkbox, content, and button
  boxShadow: '0 2px 6px rgba(0, 0, 0, 0.06)',
  opacity: completed ? 0.75 : 1,  // Slightly transparent when completed
  transition: 'all 0.2s ease',
});

// Style for the checkbox input
const checkboxStyle = {
  width: '20px',
  height: '20px',
  marginTop: '2px',
  cursor: 'pointer',
  accentColor: '#0f3460',   // Color of the checkmark (modern browsers)
  flexShrink: 0,            // Don't let the checkbox shrink
};

// Style for the content area (title + description + date)
const contentStyle = {
  flex: 1,                  // Take up all available space
  minWidth: 0,              // Allow text to wrap properly in flexbox
};

// Style for the task title text.
// Changes based on completion status.
const titleStyle = (completed) => ({
  fontSize: '16px',
  fontWeight: '600',
  margin: '0 0 4px 0',
  color: completed ? '#888' : '#1a1a2e',
  // textDecoration adds a line through the text when completed.
  // This is a classic visual indicator that something is "done".
  textDecoration: completed ? 'line-through' : 'none',
});

// Style for the task description
const descriptionStyle = (completed) => ({
  fontSize: '14px',
  color: completed ? '#aaa' : '#666',
  margin: '0 0 6px 0',
  lineHeight: '1.4',
  textDecoration: completed ? 'line-through' : 'none',
});

// Style for the creation date text
const dateStyle = {
  fontSize: '12px',
  color: '#aaa',
  margin: 0,
};

// Style for the delete button
const deleteButtonStyle = {
  padding: '6px 14px',
  backgroundColor: 'transparent',
  color: '#e74c3c',         // Red color for delete actions
  border: '2px solid #e74c3c',
  borderRadius: '6px',
  cursor: 'pointer',
  fontSize: '13px',
  fontWeight: '600',
  flexShrink: 0,            // Don't let the button shrink
  transition: 'all 0.2s',
};

// ============================================================
// Helper Function: Format Date
// ============================================================

/**
 * Converts an ISO date string into a human-readable format.
 *
 * Input:  "2024-01-15T10:30:00"
 * Output: "Jan 15, 2024, 10:30 AM"
 *
 * We use the browser's built-in Intl.DateTimeFormat API, which
 * automatically handles localization (date formats vary by country).
 *
 * @param {string} dateString - An ISO 8601 date string from the API.
 * @returns {string} A formatted, human-readable date string.
 */
function formatDate(dateString) {
  // Create a Date object from the ISO string.
  const date = new Date(dateString);

  // Use Intl.DateTimeFormat to format it nicely.
  // 'en-US' specifies American English formatting.
  return new Intl.DateTimeFormat('en-US', {
    month: 'short',    // "Jan", "Feb", etc.
    day: 'numeric',    // "15"
    year: 'numeric',   // "2024"
    hour: 'numeric',   // "10"
    minute: '2-digit', // "30"
  }).format(date);
}

// ============================================================
// TaskItem Component
// ============================================================

/**
 * Renders a single task as a card.
 *
 * Props:
 * @param {Object} task - The task data object.
 * @param {number} task.id - Unique identifier.
 * @param {string} task.title - The task title.
 * @param {string|null} task.description - Optional description.
 * @param {boolean} task.completed - Whether the task is done.
 * @param {string} task.created_at - ISO date string of creation time.
 * @param {Function} onToggleComplete - Called with (id, currentStatus) to toggle.
 * @param {Function} onDelete - Called with (id) to delete the task.
 */
function TaskItem({ task, onToggleComplete, onDelete }) {
  return (
    <div style={cardStyle(task.completed)}>
      {/* ---- Checkbox ---- */}
      {/* Clicking the checkbox toggles the task's completed status.
          The 'checked' attribute reflects the current state.
          The 'onChange' handler calls the parent's toggle function. */}
      <input
        type="checkbox"
        checked={task.completed}
        onChange={() => onToggleComplete(task.id, task.completed)}
        style={checkboxStyle}
        title={task.completed ? 'Mark as incomplete' : 'Mark as complete'}
      />

      {/* ---- Task Content ---- */}
      <div style={contentStyle}>
        {/* Task title -- with strikethrough when completed */}
        <p style={titleStyle(task.completed)}>
          {task.title}
        </p>

        {/* Task description -- only rendered if one exists.
            The && pattern: if task.description is truthy (not null/empty),
            render the <p> element. If falsy, render nothing. */}
        {task.description && (
          <p style={descriptionStyle(task.completed)}>
            {task.description}
          </p>
        )}

        {/* Creation date -- formatted for readability */}
        <p style={dateStyle}>
          Created: {formatDate(task.created_at)}
        </p>
      </div>

      {/* ---- Delete Button ---- */}
      {/* Clicking this button triggers the delete handler in TaskList.
          We pass task.id so the parent knows WHICH task to delete. */}
      <button
        onClick={() => onDelete(task.id)}
        style={deleteButtonStyle}
        title="Delete this task"
      >
        Delete
      </button>
    </div>
  );
}

// Export the component so TaskList.jsx can import it.
export default TaskItem;
