# FastAPI Todo Application

A web-based Todo Management Application built using **FastAPI, Python, PostgreSQL, SQLAlchemy, and Jinja2**. This application allows users to manage their daily tasks through a simple web interface.

## Features

- User Registration and Login
- JWT-based Authentication
- Create, Read, Update, and Delete (CRUD) Todo Tasks
- User and Admin functionality
- PostgreSQL Database Integration
- SQLAlchemy ORM for database operations
- Alembic for database migrations
- HTML, CSS, JavaScript, and Bootstrap-based frontend

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | Web framework |
| PostgreSQL | Database |
| SQLAlchemy | ORM |
| Alembic | Database migrations |
| Jinja2 | HTML templating |
| HTML & CSS | Frontend structure and styling |
| JavaScript | Frontend functionality |
| Bootstrap | UI styling |
| JWT | Authentication |

## Project Structure

```text
FastAPI-TodoApp/
│
├── alembic/
│   └── versions/
│
├── router/
│   ├── admin.py
│   ├── auth.py
│   ├── todos.py
│   └── users.py
│
├── static/
│   ├── css/
│   └── js/
│
├── template/
│   ├── add-todo.html
│   ├── edit-todo.html
│   ├── home.html
│   ├── layout.html
│   ├── login.html
│   ├── navbar.html
│   ├── register.html
│   └── todo.html
│
├── .env.example
├── .gitignore
├── alembic.ini
├── database.py
├── main.py
├── models.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sayaleenichante-a11y/FastAPI-TodoApp.git
```

### 2. Navigate to the Project Folder

```bash
cd FastAPI-TodoApp
```

### 3. Create a Virtual Environment

```bash
python -m venv fastapienv
```

Activate it on Windows:

```powershell
fastapienv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file using the provided example:

```powershell
Copy-Item .env.example .env
```

Update the `.env` file with your own configuration:

```env
SECRET_KEY=your_secret_key
ALGORITHM=HS256
DATABASE_URL=your_postgresql_connection_url
```

Never share or upload your actual `.env` file.

### 6. Configure PostgreSQL

- Install and start PostgreSQL.
- Create a database for the application.
- Update `DATABASE_URL` in your `.env` file with your database credentials.

### 7. Run Database Migrations

```bash
alembic upgrade head
```

### 8. Run the Application

From the parent directory, if the project folder is named `TodoApp`:

```bash
uvicorn TodoApp.main:app --reload
```

Open your browser:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI provides interactive API documentation.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Author

**Sayalee Nichante**

GitHub: [sayaleenichante-a11y](https://github.com/sayaleenichante-a11y)

---

If you find this project useful, feel free to explore the repository!