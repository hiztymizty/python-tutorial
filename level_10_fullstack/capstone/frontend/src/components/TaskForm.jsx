/**
 * TaskForm.jsx -- New Task Creation Form
 * ========================================
 *
 * This component renders a form where the user can type in a new task's
 * title and description, then submit it to create the task.
 *
 * It uses "controlled components" -- a React pattern where form inputs
 * are controlled by React state. Every keystroke updates the state,
 * and the input's value always reflects the current state.
 *
 * Flow:
 *   1. User types in the title input  -> state updates -> input shows new value
 *   2. User types in the description  -> state updates -> input shows new value
 *   3. User clicks "Add Task"         -> form submits  -> API call is made
 *   4. If successful: form clears, parent is notified to refresh the list
 *   5. If error: error message is displayed
 *
 * Props (passed from TaskList):
 *   - onTaskCreated: A callback function to call after a task is created
 *                    successfully. TaskList uses this to re-fetch the task list.
 */

import { useState } from 'react';
import { createTask } from '../api';

// ============================================================
// Styles
// ============================================================

// Style for the form container
const formStyle = {
  backgroundColor: '#ffffff',
  padding: '20px',
  borderRadius: '12px',
  marginBottom: '24px',
  boxShadow: '0 2px 8px rgba(0, 0, 0, 0.08)',
};

// Style for text input fields
const inputStyle = {
  width: '100%',
  padding: '10px 14px',
  border: '2px solid #e0e0e0',
  borderRadius: '8px',
  fontSize: '15px',
  fontFamily: 'inherit',
  outline: 'none',
  boxSizing: 'border-box',   // Include padding in the width calculation
  transition: 'border-color 0.2s',
};

// Style for the submit button
const buttonStyle = {
  padding: '10px 24px',
  backgroundColor: '#0f3460',
  color: '#ffffff',
  border: 'none',
  borderRadius: '8px',
  fontSize: '15px',
  fontWeight: 'bold',
  cursor: 'pointer',
  transition: 'background-color 0.2s',
};

// Style for the disabled submit button (shown while submitting)
const buttonDisabledStyle = {
  ...buttonStyle,              // Spread the base button style
  backgroundColor: '#999',     // Gray out the button
  cursor: 'not-allowed',       // Show "forbidden" cursor
};

// Style for the error message
const errorMsgStyle = {
  color: '#c00',
  fontSize: '13px',
  marginTop: '4px',
};

// ============================================================
// TaskForm Component
// ============================================================

function TaskForm({ onTaskCreated }) {
  // ---- State Variables ----

  // title: The current value of the title input field.
  // This is a "controlled input" -- React manages the value.
  const [title, setTitle] = useState('');

  // description: The current value of the description input field.
  const [description, setDescription] = useState('');

  // submitting: True while we're waiting for the API to respond.
  // Used to disable the form and show "Adding..." text.
  const [submitting, setSubmitting] = useState(false);

  // error: Validation or API error message to display.
  const [error, setError] = useState('');

  // ---- Form Submission Handler ----

  /**
   * handleSubmit is called when the user clicks "Add Task" or presses Enter.
   *
   * The 'e' parameter is the form submission event. We call
   * e.preventDefault() to stop the browser from doing its default
   * behavior (which would reload the page -- we don't want that!).
   */
  async function handleSubmit(e) {
    // Prevent the browser from refreshing the page on form submit.
    // In a traditional (non-React) website, forms cause a page reload.
    // In React, we handle everything with JavaScript instead.
    e.preventDefault();

    // ---- Validation ----
    // Check that the user entered a title. .trim() removes whitespace
    // so that a title of just spaces doesn't pass validation.
    if (!title.trim()) {
      setError('Please enter a task title.');
      return; // Stop here -- don't submit the form
    }

    // Clear any previous error message
    setError('');

    try {
      setSubmitting(true); // Show "Adding..." state

      // Call the API to create the task.
      // We build an object with title (always) and description (only if provided).
      const taskData = {
        title: title.trim(),
      };

      // Only include description if the user typed something.
      // This avoids sending an empty string to the API.
      if (description.trim()) {
        taskData.description = description.trim();
      }

      // Send the data to the backend API
      await createTask(taskData);

      // ---- Success! Clear the form ----
      // Reset both inputs to empty strings so the user can add another task.
      setTitle('');
      setDescription('');

      // Notify the parent component (TaskList) that a new task was created.
      // TaskList will re-fetch the task list to show the new task.
      if (onTaskCreated) {
        onTaskCreated();
      }
    } catch (err) {
      // If the API call fails, show an error message.
      console.error('Failed to create task:', err);
      setError('Failed to create task. Is the backend running?');
    } finally {
      // Stop showing the "Adding..." state, whether it succeeded or failed.
      setSubmitting(false);
    }
  }

  // ---- Render the Form ----
  return (
    <form onSubmit={handleSubmit} style={formStyle}>
      <h3 style={{ margin: '0 0 16px 0', color: '#16213e' }}>
        Add New Task
      </h3>

      {/* ---- Title Input ---- */}
      <div style={{ marginBottom: '12px' }}>
        {/* The label tells screen readers what this input is for.
            htmlFor connects the label to the input (clicking the label
            focuses the input). */}
        <label
          htmlFor="title"
          style={{ display: 'block', marginBottom: '4px', fontWeight: '600', fontSize: '14px' }}
        >
          Title *
        </label>

        {/* This is a "controlled input":
            - value={title} makes the input display whatever is in the 'title' state
            - onChange updates the state on every keystroke
            This means React is always in sync with what the user sees. */}
        <input
          id="title"
          type="text"
          placeholder="What needs to be done?"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          disabled={submitting}
          style={inputStyle}
        />
      </div>

      {/* ---- Description Input ---- */}
      <div style={{ marginBottom: '16px' }}>
        <label
          htmlFor="description"
          style={{ display: 'block', marginBottom: '4px', fontWeight: '600', fontSize: '14px' }}
        >
          Description (optional)
        </label>
        <input
          id="description"
          type="text"
          placeholder="Add some details..."
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          disabled={submitting}
          style={inputStyle}
        />
      </div>

      {/* ---- Error Message ---- */}
      {/* Only shown when there's an error (validation or API failure) */}
      {error && (
        <p style={errorMsgStyle}>{error}</p>
      )}

      {/* ---- Submit Button ---- */}
      <button
        type="submit"
        disabled={submitting}
        style={submitting ? buttonDisabledStyle : buttonStyle}
      >
        {/* Show different text depending on whether we're submitting.
            This gives the user feedback that something is happening. */}
        {submitting ? 'Adding...' : 'Add Task'}
      </button>
    </form>
  );
}

// Export the component so TaskList.jsx can import it.
export default TaskForm;
