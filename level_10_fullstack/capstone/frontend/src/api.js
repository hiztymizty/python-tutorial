/**
 * api.js -- API Helper Functions
 * ================================
 *
 * This file provides helper functions for communicating with the
 * FastAPI backend. Instead of writing HTTP request code in every
 * component, we centralize it here.
 *
 * We use "axios", a popular HTTP client library. It's similar to
 * the built-in fetch() API but with some nice extras:
 *   - Automatic JSON parsing (no need to call .json())
 *   - Better error handling
 *   - Request/response interceptors
 *   - Simpler syntax
 *
 * Each function corresponds to one API endpoint on the backend:
 *   getTasks()     --> GET    /tasks
 *   createTask()   --> POST   /tasks
 *   updateTask()   --> PUT    /tasks/{id}
 *   deleteTask()   --> DELETE /tasks/{id}
 */

import axios from 'axios';

// ============================================================
// API Base URL
// ============================================================

// This is the address where our FastAPI backend is running.
// All API requests will be sent to this URL + the endpoint path.
//
// Example: API_URL + "/tasks" = "http://localhost:8000/tasks"
//
// If you deploy this to a real server, you'd change this URL
// to your server's address (e.g., "https://api.mysite.com").
const API_URL = "http://localhost:8000";

// ============================================================
// getTasks -- Fetch All Tasks
// ============================================================

/**
 * Fetch all tasks from the backend, with optional filtering.
 *
 * @param {boolean|null} completed - Optional filter:
 *   - true: only completed tasks
 *   - false: only active (incomplete) tasks
 *   - null/undefined: all tasks
 *
 * @returns {Promise<Array>} A promise that resolves to an array of task objects.
 *
 * Examples:
 *   const allTasks = await getTasks();           // All tasks
 *   const doneTasks = await getTasks(true);      // Completed only
 *   const activeTasks = await getTasks(false);   // Active only
 *
 * API call:
 *   GET http://localhost:8000/tasks
 *   GET http://localhost:8000/tasks?completed=true
 */
export async function getTasks(completed = null) {
  // Build the query parameters object.
  // axios will convert { completed: true } into "?completed=true" in the URL.
  const params = {};
  if (completed !== null) {
    params.completed = completed;
  }

  // Send a GET request to the /tasks endpoint.
  // axios.get() returns a response object; the actual data is in response.data
  const response = await axios.get(`${API_URL}/tasks`, { params });

  // Return just the data (an array of task objects), not the full response.
  return response.data;
}

// ============================================================
// createTask -- Create a New Task
// ============================================================

/**
 * Create a new task by sending data to the backend.
 *
 * @param {Object} task - The task to create.
 * @param {string} task.title - The task title (required).
 * @param {string} [task.description] - Optional description.
 *
 * @returns {Promise<Object>} The newly created task (with id and created_at).
 *
 * Example:
 *   const newTask = await createTask({
 *     title: "Buy groceries",
 *     description: "Milk, eggs, bread"
 *   });
 *   console.log(newTask.id); // The auto-generated ID
 *
 * API call:
 *   POST http://localhost:8000/tasks
 *   Body: {"title": "Buy groceries", "description": "Milk, eggs, bread"}
 */
export async function createTask(task) {
  // Send a POST request with the task data as the request body.
  // axios automatically converts the JavaScript object to JSON.
  const response = await axios.post(`${API_URL}/tasks`, task);
  return response.data;
}

// ============================================================
// updateTask -- Update an Existing Task
// ============================================================

/**
 * Update an existing task (e.g., toggle completed, change title).
 *
 * @param {number} id - The ID of the task to update.
 * @param {Object} data - The fields to update.
 * @param {string} [data.title] - New title (optional).
 * @param {string} [data.description] - New description (optional).
 * @param {boolean} [data.completed] - New completion status (optional).
 *
 * @returns {Promise<Object>} The updated task object.
 *
 * Examples:
 *   // Mark task #1 as completed
 *   await updateTask(1, { completed: true });
 *
 *   // Change the title of task #3
 *   await updateTask(3, { title: "New title" });
 *
 * API call:
 *   PUT http://localhost:8000/tasks/1
 *   Body: {"completed": true}
 */
export async function updateTask(id, data) {
  // Send a PUT request to the specific task's endpoint.
  // The task ID is part of the URL path.
  const response = await axios.put(`${API_URL}/tasks/${id}`, data);
  return response.data;
}

// ============================================================
// deleteTask -- Delete a Task
// ============================================================

/**
 * Delete a task permanently from the database.
 *
 * @param {number} id - The ID of the task to delete.
 *
 * @returns {Promise<Object>} A confirmation message from the server.
 *
 * Example:
 *   await deleteTask(5); // Deletes task with id=5
 *
 * API call:
 *   DELETE http://localhost:8000/tasks/5
 */
export async function deleteTask(id) {
  // Send a DELETE request to the specific task's endpoint.
  // No request body is needed -- the ID in the URL tells the
  // server which task to delete.
  const response = await axios.delete(`${API_URL}/tasks/${id}`);
  return response.data;
}
