# Assignment 8: Full Stack Application Project Report
**Course:** Advanced Python Programming
**Student:** Satwi

## 1. Application Idea
The implemented application is a **Task Management System**. It allows users to track their daily tasks with descriptions and different completion statuses. Users can add new tasks, view all existing tasks, and delete tasks they no longer need. The clear and intuitive user interface ensures that managing tasks is simple and efficient. The application fulfills the requirement of demonstrating full-stack functionality by robustly tying a dynamic React frontend to a fast asynchronous Python backend that persists data.

## 2. Technologies Used
- **Frontend:** ReactJS (bootstrapped with Vite). React provides a component-based architecture for managing UI state dynamically and interactively. CSS is used for basic, clean styling.
- **Backend API:** FastAPI (Python). FastAPI is an extremely fast and modern web framework for building APIs. It perfectly suits the "Advanced Python Programming" course requirements.
- **Database:** TinyDB. TinyDB is a lightweight, document-oriented NoSQL database written in pure Python. It was chosen to provide seamless NoSQL functionality without requiring complex external server installations (like MongoDB) for the reviewer.
- **Communication:** The Fetch API (JavaScript) is used on the frontend to make HTTP REST calls (GET, POST, DELETE) to the FastAPI backend. Uvicorn is used as the ASGI server.

## 3. Database Structure
The NoSQL database is handled by TinyDB, which stores documents in a local JSON file (`database.json`). 
Each document in the `tasks` collection follows this structure:

```json
{
  "title": "Complete Assignment 8",
  "description": "Build a full-stack application using React and FastAPI.",
  "status": "In Progress"
}
```
TinyDB automatically assigns a unique, auto-incrementing `doc_id` to each document, which acts as the unique identifier for retrieving, updating, and deleting tasks.

## 4. How the Frontend Communicates with the Backend
The frontend and backend interact via a RESTful API. 
1. **Fetching Data:** When the React `App` component mounts, it uses the `useEffect` hook to send an HTTP `GET` request to `http://localhost:8000/api/tasks`. The backend queries the TinyDB NoSQL database, formats the documents (including the injected `doc_id` as `id`), and returns them as a JSON array.
2. **Adding Data:** When the user submits the `TaskForm`, the frontend sends an HTTP `POST` request containing a JSON payload with the task details to the same endpoint. The backend validates this payload using Pydantic, inserts it into TinyDB, and returns the newly created task object.
3. **Deleting Data:** When the user clicks the delete button on a `TaskList` item, an HTTP `DELETE` request is sent to `http://localhost:8000/api/tasks/{task_id}`. The backend removes the corresponding document from TinyDB.

The backend exposes a CORS middleware configuration that explicitly allows the React development server to interact with the API securely without Cross-Origin browser blocks.
