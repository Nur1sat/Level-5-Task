# 📚 Student Directory API

A secure RESTful API for managing student records, built with FastAPI and SQLAlchemy.

## 🚀 Features

- **Complete CRUD Operations** - Create, Read, Update, and Delete student records
- **Input Validation** - Robust validation for all fields using Pydantic
- **Error Handling** - Proper HTTP status codes and error messages
- **CORS Support** - Ready for frontend integration
- **Database Management** - SQLAlchemy ORM with migrations and seeders
- **Auto-Documentation** - Interactive API docs with Swagger UI
- **Clean Architecture** - Well-organized code structure following best practices

## 📋 Technologies Used

- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **Pydantic** - Data validation using Python type annotations
- **Uvicorn** - Lightning-fast ASGI server
- **SQLite** - Default database (easily configurable for PostgreSQL/MySQL)
- **Python 3.9+** - Programming language

## 📁 Project Structure

```
student-directory-api/
│
├── main.py                 # Application entry point
├── database.py             # Database configuration
├── seed.py                 # Database seeder script
│
├── models/
│   └── student.py          # Student database model
│
├── schemas/
│   └── student.py          # Pydantic schemas for validation
│
├── routers/
│   └── students.py         # API route handlers
│
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore file
└── README.md               # Project documentation
```

## 🛠️ Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Setup Steps

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd student-directory-api
```

2. **Create and activate virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
# Copy the example file
cp .env.example .env

# Edit .env file with your configuration
# Default SQLite database is already configured
```

5. **Seed the database** (Optional but recommended)
```bash
python seed.py
```

## 🚀 Running the API

### Development Mode

```bash
uvicorn main:app --reload
```

The API will be available at: `http://localhost:8000`

### Production Mode

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 📖 API Documentation

Once the server is running, you can access:

- **Interactive API Documentation (Swagger UI)**: http://localhost:8000/docs
- **Alternative Documentation (ReDoc)**: http://localhost:8000/redoc

## 🔌 API Endpoints

### Base URL: `http://localhost:8000/api`

| Method | Endpoint | Description | Status Codes |
|--------|----------|-------------|--------------|
| GET | `/students` | Get all students | 200, 500 |
| GET | `/students/{id}` | Get student by ID | 200, 404, 500 |
| POST | `/students` | Create new student | 201, 400, 500 |
| PUT | `/students/{id}` | Update student | 200, 400, 404, 500 |
| DELETE | `/students/{id}` | Delete student | 200, 404, 500 |

### Request/Response Examples

#### 1. Get All Students
```bash
GET /api/students
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "name": "John Doe",
    "age": 20,
    "group": "CS-101",
    "email": "john.doe@example.com",
    "avatar_url": "https://i.pravatar.cc/150?img=1",
    "created_at": "2025-10-26T10:00:00",
    "updated_at": "2025-10-26T10:00:00"
  }
]
```

#### 2. Get Student by ID
```bash
GET /api/students/1
```

**Response (200 OK):**
```json
{
  "id": 1,
  "name": "John Doe",
  "age": 20,
  "group": "CS-101",
  "email": "john.doe@example.com",
  "avatar_url": "https://i.pravatar.cc/150?img=1",
  "created_at": "2025-10-26T10:00:00",
  "updated_at": "2025-10-26T10:00:00"
}
```

**Response (404 Not Found):**
```json
{
  "detail": "Student with ID 999 not found"
}
```

#### 3. Create New Student
```bash
POST /api/students
Content-Type: application/json
```

**Request Body:**
```json
{
  "name": "Alice Johnson",
  "age": 21,
  "group": "CS-106",
  "email": "alice.johnson@example.com",
  "avatar_url": "https://i.pravatar.cc/150?img=20"
}
```

**Response (201 Created):**
```json
{
  "id": 11,
  "name": "Alice Johnson",
  "age": 21,
  "group": "CS-106",
  "email": "alice.johnson@example.com",
  "avatar_url": "https://i.pravatar.cc/150?img=20",
  "created_at": "2025-10-26T11:00:00",
  "updated_at": "2025-10-26T11:00:00"
}
```

**Response (400 Bad Request):**
```json
{
  "detail": "Student with email alice.johnson@example.com already exists"
}
```

#### 4. Update Student
```bash
PUT /api/students/1
Content-Type: application/json
```

**Request Body:**
```json
{
  "name": "John Doe Updated",
  "age": 21,
  "group": "CS-102",
  "email": "john.doe@example.com",
  "avatar_url": "https://i.pravatar.cc/150?img=1"
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "name": "John Doe Updated",
  "age": 21,
  "group": "CS-102",
  "email": "john.doe@example.com",
  "avatar_url": "https://i.pravatar.cc/150?img=1",
  "created_at": "2025-10-26T10:00:00",
  "updated_at": "2025-10-26T11:30:00"
}
```

#### 5. Delete Student
```bash
DELETE /api/students/1
```

**Response (200 OK):**
```json
{
  "message": "Student John Doe (ID: 1) successfully deleted"
}
```

## ✅ Validation Rules

- **Name**: Required, minimum 2 characters
- **Age**: Required, integer between 16-100
- **Group**: Required, non-empty string
- **Email**: Required, valid email format, must be unique
- **Avatar URL**: Optional, must be valid URL starting with http:// or https://

## 🗄️ Database Configuration

### Using SQLite (Default)
```env
DATABASE_URL=sqlite:///./students.db
```

### Using PostgreSQL
```env
DATABASE_URL=postgresql://username:password@localhost/students_db
```

Install PostgreSQL driver:
```bash
pip install psycopg2-binary
```

### Using MySQL
```env
DATABASE_URL=mysql+pymysql://username:password@localhost/students_db
```

Install MySQL driver:
```bash
pip install pymysql
```

## 🧪 Testing the API

### Using cURL

**Get all students:**
```bash
curl http://localhost:8000/api/students
```

**Create a student:**
```bash
curl -X POST http://localhost:8000/api/students \
  -H "Content-Type: application/json"