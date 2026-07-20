# Medical Task Annotation Platform

A full-stack web application that combines a Kanban-style task manager with an interactive image annotation tool.

## Live Demo

https://vai-fullstack-frontend.onrender.com

## Demo Credentials

Username: admin  
Password: 000

> The backend is hosted on Render's free plan, so the first request may take up to around one minute after inactivity.

## Features

- JWT-based authentication
- User-specific task management
- Kanban board with To Do, In Progress, and Done columns
- Drag-and-drop task status updates
- Create, edit, and delete tasks
- Task priority, due date, and tags
- Interactive polygon image annotation
- Select and delete saved polygons
- Persistent data through Django REST APIs
- Responsive dashboard interface

## Tech Stack

### Frontend

- React
- TypeScript
- Vite
- Tailwind CSS
- Axios
- React Router
- React Konva
- Hello Pangea DnD
- Lucide React

### Backend

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite
- Gunicorn
- Django CORS Headers

## Project Structure

```text
medical-task-annotation-platform/
├── frontend/
├── backend/
├── .gitignore
└── README.md
## Local Setup

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser_if_needed
python manage.py runserver
```

### Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

## Repository Links

- Combined repository: https://github.com/ishmam-azmine/medical-task-annotation-platform
- Live demo: https://vai-fullstack-frontend.onrender.com

## Author

Ishmam Azmine

GitHub: https://github.com/ishmam-azmine