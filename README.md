# TODO App - Full Stack Application

A modern, full-stack TODO application with Flask backend and React frontend.

## Features

- ✅ Create, complete, and delete tasks
- 💾 Persistent data storage with SQLite database
- 👥 Multi-user support with automatic user identification
- 🎨 Modern UI with Tailwind CSS and shadcn/ui
- 📱 Responsive design for all devices
- ⚡ Real-time task statistics

## Tech Stack

### Backend
- **Flask** - Python web framework
- **SQLAlchemy** - ORM for database operations
- **SQLite** - Embedded database
- **Gunicorn** - Production WSGI server
- **Flask-CORS** - Cross-origin resource sharing

### Frontend
- **React** - UI framework
- **Vite** - Build tool
- **Tailwind CSS** - Utility-first CSS framework
- **shadcn/ui** - High-quality UI components
- **Lucide Icons** - Icon library

## Quick Start

### Local Development

1. Clone the repository:
```bash
git clone https://github.com/hswell/todo-app-fullstack.git
cd todo-app-fullstack
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python src/main.py
```

5. Open your browser and visit `http://localhost:5000`

### Production Deployment

#### Deploy to Render

1. Fork this repository
2. Sign up at [Render.com](https://render.com)
3. Click "New +" → "Web Service"
4. Connect your GitHub repository
5. Configure the service:
   - **Name**: todo-app (or your preferred name)
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn src.main:app`
6. Click "Create Web Service"

Your app will be live at `https://your-app-name.onrender.com` in a few minutes!

## Project Structure

```
todo_backend/
├── src/
│   ├── models/
│   │   └── todo.py          # Database models
│   ├── routes/
│   │   └── todo.py          # API routes
│   ├── static/              # Frontend build files
│   │   ├── assets/
│   │   ├── index.html
│   │   └── favicon.ico
│   ├── database/
│   │   └── app.db           # SQLite database
│   └── main.py              # Flask application entry
├── requirements.txt         # Python dependencies
├── Dockerfile              # Docker configuration
└── README.md               # This file
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/todos/<user_id>` | Get all tasks for a user |
| POST | `/api/todos` | Create a new task |
| PUT | `/api/todos/<todo_id>` | Update task status |
| DELETE | `/api/todos/<todo_id>` | Delete a task |

## Database Schema

### todos table

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| user_id | TEXT | User identifier |
| title | TEXT | Task title |
| completed | BOOLEAN | Completion status |
| created_at | DATETIME | Creation timestamp |

## Environment Variables

No environment variables required for basic operation. The app uses SQLite with a local database file.

## License

MIT License - feel free to use this project for learning or production!

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

If you encounter any issues, please open an issue on GitHub.

---

Built with ❤️ using Flask and React
