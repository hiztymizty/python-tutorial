/**
 * TaskList.jsx -- Main Task List Page
 * =====================================
 *
 * This is the main page of the task manager. It:
 *   1. Fetches all tasks from the API when the page loads
 *   2. Displays filter buttons (All, Active, Completed)
 *   3. Shows the TaskForm component for adding new tasks
 *   4. Renders a TaskItem component for each task
 *   5. Handles loading and empty states
 *
 * State management:
 *   - tasks: Array of task objects fetched from the API
 *   - filter: Currently selected filter ("all", "active", "completed")
 *   - loading: Whether we're currently fetching data
 *   - error: Any error message from a failed API call
 *
 * Data flow:
 *   TaskList (fetches data, manages state)
 *   ├── TaskForm (creates new tasks, calls back to TaskList)
 *   └── TaskItem (displays each task, calls back to TaskList for updates/deletes)
 */

import { useState, useEffect } from 'react';
import { getTasks, updateTask, deleteTask } from '../api';
import TaskForm from './TaskForm';
import TaskItem from './TaskItem';

// ============================================================
// Styles
// ============================================================

// Style for the filter buttons container
const filterContainerStyle = {
  display: 'flex',
  gap: '8px',
  marginBottom: '20px',
};

// Function that returns a style for a filter button.
// "active" buttons get a different color to show which filter is selected.
// This is a function (not a plain object) because the style depends on
// whether the button is active or not.
const filterButtonStyle = (isActive) => ({
  padding: '8px 16px',
  border: 'none',
  borderRadius: '6px',
  cursor: 'pointer',
  fontWeight: isActive ? 'bold' : 'normal',
  backgroundColor: isActive ? '#0f3460' : '#e0e0e0',
  color: isActive ? '#ffffff' : '#333333',
  fontSize: '14px',
  transition: 'all 0.2s',
});

// Style for the task count summary text
const summaryStyle = {
  color: '#666',
  fontSize: '14px',
  marginBottom: '16px',
};

// Style for the loading spinner message
const loadingStyle = {
  textAlign: 'center',
  padding: '40px',
  color: '#666',
  fontSize: '16px',
};

// Style for error messages
const errorStyle = {
  backgroundColor: '#ffe0e0',
  color: '#c00',
  padding: '12px 16px',
  borderRadius: '8px',
  marginBottom: '16px',
  fontSize: '14px',
};

// Style for the empty state (when no tasks match the filter)
const emptyStyle = {
  textAlign: 'center',
  padding: '40px 20px',
  color: '#888',
  fontSize: '16px',
  backgroundColor: '#ffffff',
  borderRadius: '12px',
  border: '2px dashed #ddd',
};

// ============================================================
// TaskList Component
// ============================================================

function TaskList() {
  // ---- State Variables ----
  // useState() creates a piece of state and a function to update it.
  // When state changes, React re-renders the component to show new data.

  // tasks: The array of task objects fetched from the API.
  // Initially empty -- will be filled when the API responds.
  const [tasks, setTasks] = useState([]);

  // filter: Which tasks to show. One of: "all", "active", "completed"
  const [filter, setFilter] = useState('all');

  // loading: True while we're waiting for the API to respond.
  // We show a loading message during this time.
  const [loading, setLoading] = useState(true);

  // error: If an API call fails, we store the error message here
  // to display it to the user.
  const [error, setError] = useState(null);

  // ---- Fetch Tasks from the API ----

  /**
   * fetchTasks() calls the API to get tasks based on the current filter.
   *
   * It's defined inside the component so it can access the state
   * variables (filter, setTasks, etc.).
   *
   * This function is called:
   *   1. When the component first mounts (page loads)
   *   2. When the filter changes
   *   3. After creating, updating, or deleting a task
   */
  async function fetchTasks() {
    try {
      setLoading(true);   // Show loading state
      setError(null);     // Clear any previous errors

      // Determine which filter value to pass to the API:
      //   "all"       -> null (no filter, get everything)
      //   "active"    -> false (only tasks where completed=false)
      //   "completed" -> true (only tasks where completed=true)
      let completedParam = null;
      if (filter === 'active') completedParam = false;
      if (filter === 'completed') completedParam = true;

      // Call our API helper function (defined in api.js)
      const data = await getTasks(completedParam);

      // Update the tasks state with the API response.
      // This triggers a re-render, showing the tasks on screen.
      setTasks(data);
    } catch (err) {
      // If the API call fails (network error, server down, etc.),
      // store the error message to display to the user.
      console.error('Failed to fetch tasks:', err);
      setError('Failed to load tasks. Is the backend server running?');
    } finally {
      // Whether the call succeeded or failed, stop showing the loading state.
      // "finally" runs in both cases.
      setLoading(false);
    }
  }

  // ---- useEffect: Run fetchTasks When Filter Changes ----

  // useEffect() runs code when the component mounts or when
  // specific values change. It's React's way of handling "side effects"
  // (things that happen outside of rendering, like API calls).
  //
  // The [filter] dependency array means: "Run this effect whenever
  // the 'filter' value changes." It also runs once on the initial mount.
  useEffect(() => {
    fetchTasks();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [filter]);

  // ---- Event Handlers ----

  /**
   * Called when a new task is successfully created by TaskForm.
   * We re-fetch the task list to include the new task.
   */
  function handleTaskCreated() {
    fetchTasks();
  }

  /**
   * Called when a task's completed status is toggled in TaskItem.
   * We call the API to update the task, then re-fetch the list.
   *
   * @param {number} taskId - The ID of the task to toggle.
   * @param {boolean} currentStatus - The current completed status.
   */
  async function handleToggleComplete(taskId, currentStatus) {
    try {
      // Send the opposite of the current status to the API.
      // If it was completed (true), mark it incomplete (false), and vice versa.
      await updateTask(taskId, { completed: !currentStatus });

      // Re-fetch tasks to update the list with the change.
      fetchTasks();
    } catch (err) {
      console.error('Failed to update task:', err);
      setError('Failed to update task. Please try again.');
    }
  }

  /**
   * Called when the delete button is clicked in TaskItem.
   * We call the API to delete the task, then re-fetch the list.
   *
   * @param {number} taskId - The ID of the task to delete.
   */
  async function handleDelete(taskId) {
    try {
      await deleteTask(taskId);

      // Re-fetch tasks to remove the deleted task from the list.
      fetchTasks();
    } catch (err) {
      console.error('Failed to delete task:', err);
      setError('Failed to delete task. Please try again.');
    }
  }

  // ---- Calculate Summary Statistics ----
  // These numbers are shown below the filter buttons to give the user
  // a quick overview of their tasks.
  const totalTasks = tasks.length;
  const completedCount = tasks.filter(t => t.completed).length;
  const activeCount = tasks.filter(t => !t.completed).length;

  // ---- Render the Component ----
  return (
    <div>
      {/* Page heading */}
      <h2 style={{ color: '#16213e', marginBottom: '20px' }}>
        My Tasks
      </h2>

      {/* ---- Task Creation Form ---- */}
      {/* TaskForm is a child component that renders the "add task" form.
          We pass handleTaskCreated as a callback so TaskForm can tell us
          when a new task was successfully created. */}
      <TaskForm onTaskCreated={handleTaskCreated} />

      {/* ---- Filter Buttons ---- */}
      {/* These buttons let the user choose which tasks to display.
          Clicking a button updates the 'filter' state, which triggers
          useEffect to re-fetch tasks with the new filter. */}
      <div style={filterContainerStyle}>
        <button
          style={filterButtonStyle(filter === 'all')}
          onClick={() => setFilter('all')}
        >
          All
        </button>
        <button
          style={filterButtonStyle(filter === 'active')}
          onClick={() => setFilter('active')}
        >
          Active
        </button>
        <button
          style={filterButtonStyle(filter === 'completed')}
          onClick={() => setFilter('completed')}
        >
          Completed
        </button>
      </div>

      {/* ---- Task Count Summary ---- */}
      {/* Show how many tasks are displayed and their completion status.
          Only show this when we have tasks and aren't loading. */}
      {!loading && tasks.length > 0 && (
        <p style={summaryStyle}>
          Showing {totalTasks} task{totalTasks !== 1 ? 's' : ''}
          {filter === 'all' && ` (${activeCount} active, ${completedCount} completed)`}
        </p>
      )}

      {/* ---- Error Message ---- */}
      {/* If an API call failed, show the error message.
          The && operator is a common React pattern: if 'error' is truthy,
          render the element after &&. If falsy, render nothing. */}
      {error && (
        <div style={errorStyle}>
          {error}
        </div>
      )}

      {/* ---- Loading State ---- */}
      {/* Show a loading message while waiting for the API response. */}
      {loading && (
        <div style={loadingStyle}>
          Loading tasks...
        </div>
      )}

      {/* ---- Empty State ---- */}
      {/* If we're done loading and there are no tasks, show a helpful message.
          The message changes based on which filter is active. */}
      {!loading && tasks.length === 0 && (
        <div style={emptyStyle}>
          {filter === 'all' && (
            <>
              <p style={{ fontSize: '24px', marginBottom: '8px' }}>No tasks yet</p>
              <p>Add your first task using the form above!</p>
            </>
          )}
          {filter === 'active' && (
            <>
              <p style={{ fontSize: '24px', marginBottom: '8px' }}>All done!</p>
              <p>No active tasks. Great job!</p>
            </>
          )}
          {filter === 'completed' && (
            <>
              <p style={{ fontSize: '24px', marginBottom: '8px' }}>Nothing completed yet</p>
              <p>Complete some tasks and they will appear here.</p>
            </>
          )}
        </div>
      )}

      {/* ---- Task List ---- */}
      {/* Map over the tasks array and render a TaskItem for each one.
          .map() transforms each task object into a TaskItem component.

          The 'key' prop is required by React when rendering lists.
          It helps React efficiently update the DOM by identifying
          which items changed, were added, or were removed.
          We use task.id because it's unique and stable. */}
      {!loading && tasks.map(task => (
        <TaskItem
          key={task.id}
          task={task}
          onToggleComplete={handleToggleComplete}
          onDelete={handleDelete}
        />
      ))}
    </div>
  );
}

// Export the component so App.jsx can use it as a route.
export default TaskList;
