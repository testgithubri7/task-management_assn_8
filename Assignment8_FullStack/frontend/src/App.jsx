import { useState, useEffect } from 'react';
import TaskForm from './components/TaskForm';
import TaskList from './components/TaskList';
import './App.css';

function App() {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Fetch tasks when component mounts
  useEffect(() => {
    const fetchTasks = async () => {
      try {
        const response = await fetch('http://localhost:8000/api/tasks');
        if (!response.ok) {
          throw new Error('Failed to fetch tasks');
        }
        const data = await response.json();
        setTasks(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchTasks();
  }, []);

  const handleTaskAdded = (newTask) => {
    setTasks([...tasks, newTask]);
  };

  const handleTaskDeleted = (taskId) => {
    setTasks(tasks.filter(task => task.id !== taskId));
  };

  return (
    <div className="app-container">
      <header>
        <h1>Task Management System</h1>
      </header>
      <main>
        {error && <p className="error-message">{error}</p>}
        <TaskForm onTaskAdded={handleTaskAdded} />
        {loading ? (
          <p>Loading tasks...</p>
        ) : (
          <TaskList tasks={tasks} onDeleteTask={handleTaskDeleted} />
        )}
      </main>
      <footer>
        <p>Assignment 8: Full Stack Application Project</p>
      </footer>
    </div>
  );
}

export default App;
