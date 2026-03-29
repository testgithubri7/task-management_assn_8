# Assignment 8: Full Stack Application Setup Instructions

This README provides instructions on how to run the Task Management Application locally so you can take the necessary **screenshots** for your assignment submission.

## Prerequisites
- Node.js (for the React Frontend)
- Python 3.8+ (for the FastAPI Backend)

## 1. Running the Backend
1. Open a terminal and navigate to the `backend` folder:
   ```bash
   cd Assignment8_FullStack/backend
   ```
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the FastAPI backend server:
   ```bash
   uvicorn main:app --reload
   ```
4. The backend API is now running at `http://localhost:8000`. You can also view the interactive API documentation at `http://localhost:8000/docs`.

## 2. Running the Frontend
1. Open a **new** terminal window and navigate to the `frontend` folder:
   ```bash
   cd Assignment8_FullStack/frontend
   ```
2. Install the Node modules:
   ```bash
   npm install
   ```
3. Start the React development server:
   ```bash
   npm run dev
   ```
4. The frontend is now running at `http://localhost:5173`. Open this URL in your browser.

## 3. Taking Screenshots for Submission
Once both servers are running, follow these steps to capture the required screenshots for Blackboard:
1. **Application Interface**: Take a screenshot of the empty React application at `http://localhost:5173`.
2. **Data being added**: Fill out the "Add New Task" form and take a screenshot before clicking "Add Task".
3. **Data displayed in the frontend**: After adding a few tasks, take a screenshot of the Task List on the frontend showing the loaded data.
4. **Data stored in the database**: Open the `backend/database.json` file in a text editor (like VS Code or Notepad) and take a screenshot of the raw JSON NoSQL data proving it was saved successfully.

## 4. Final Submission
Submit the following on Blackboard:
- `Lastname_Firstname_FullStack_Project.zip` (already created for you in the parent directory)
- `Report.md` (convert this to PDF or Word if needed)
- The 4 screenshots you took from testing the application locally.
