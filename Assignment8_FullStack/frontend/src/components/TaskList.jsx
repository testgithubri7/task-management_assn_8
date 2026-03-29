import React from 'react';

function TaskList({ tasks, onDeleteTask }) {
  const handleDelete = async (taskId) => {
    try {
      const response = await fetch(`http://localhost:8000/api/tasks/${taskId}`, {
        method: 'DELETE',
      });
      if (response.ok) {
        onDeleteTask(taskId);
      } else {
        console.error('Failed to delete task');
      }
    } catch (error) {
      console.error('Error:', error);
    }
  };

  if (tasks.length === 0) {
    return <p className="no-tasks">No tasks available. Add one above!</p>;
  }

  return (
    <div className="task-list">
      <h2>Task List</h2>
      <ul>
        {tasks.map((task) => (
          <li key={task.id} className="task-item">
            <div className="task-details">
              <h3>{task.title}</h3>
              <p>{task.description}</p>
              <span className={`status ${task.status.replace(/\s+/g, '-').toLowerCase()}`}>
                {task.status}
              </span>
            </div>
            <button
              onClick={() => handleDelete(task.id)}
              className="delete-button"
            >
              Delete
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default TaskList;
