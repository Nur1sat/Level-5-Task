# 🚀 Quick Start Guide - Student Directory API

Get your API up and running in 5 minutes!

## ⚡ Quick Setup (Copy & Paste)

### 1. Create Project Structure

```bash
mkdir student-directory-api
cd student-directory-api

# Create folders
mkdir models schemas routers

# Create empty __init__.py files
touch models/__init__.py
touch schemas/__init__.py
touch routers/__init__.py
```

### 2. Create Virtual Environment & Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install fastapi uvicorn sqlalchemy pydantic[email] python-dotenv
```

### 3. Copy All Code Files

Copy the following files from the artifacts:
- `main.py` → Root directory
- `database.py` → Root directory
- `seed.py` → Root directory
- `models/student.py` → models folder
- `schemas/student.py` → schemas folder
- `routers/students.py` → routers folder
- `.env.example` → Root directory (rename to `.env`)
- `.gitignore` → Root directory
- `requirements.txt` → Root directory

### 4. Initialize Database with Sample Data

```bash
python seed.py
```

### 5. Run the API

```bash
uvicorn main:app --reload
```

### 6. Test It!

Open your browser and go to:
- **API Documentation**: http://localhost:8000/docs
- **API Test**: http://localhost:8000/api/students

## 🧪 Test Commands

```bash
# Get all students
curl http://localhost:8000/api/students

# Get student by ID
curl http://localhost:8000/api/students/1

# Create new student
curl -X POST http://localhost:8000/api/students \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice Wonder",
    "age": 22,
    "group": "CS-201",
    "email": "alice@example.com",
    "avatar_url": "https://i.pravatar.cc/150?img=25"
  }'

# Update student
curl -X PUT http://localhost:8000/api/students/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Updated",
    "age": 21,
    "group": "CS-102",
    "email": "john.doe@example.com",
    "avatar_url": "https://i.pravatar.cc/150?img=1"
  }'

# Delete student
curl -X DELETE http://localhost:8000/api/students/1
```

## 📋 File Checklist

Make sure you have all these files:

```
student-directory-api/
├── main.py                 ✓
├── database.py             ✓
├── seed.py                 ✓
├── requirements.txt        ✓
├── .env                    ✓
├── .gitignore              ✓
├── models/
│   ├── __init__.py         ✓
│   └── student.py          ✓
├── schemas/
│   ├── __init__.py         ✓
│   └── student.py          ✓
└── routers/
    ├── __init__.py         ✓
    └── students.py         ✓
```

## 🔍 Verify Installation

Run these checks to make sure everything works:

1. **Check Python version**
```bash
python --version  # Should be 3.9+
```

2. **Check installed packages**
```bash
pip list
```

3. **Check if server starts**
```bash
uvicorn main:app --reload
# Should see: "Application startup complete"
```

4. **Check database**
```bash
# File students.db should exist in root directory
ls -la students.db  # Mac/Linux
dir students.db     # Windows
```

5. **Check API response**
```bash
curl http://localhost:8000/api/students
# Should return JSON array with 10 students
```

## ⚠️ Common Issues & Solutions

### Issue: "Module not found"
**Solution:**
```bash
# Make sure venv is activated
pip install -r requirements.txt
```

### Issue: "Port 8000 already in use"
**Solution:**
```bash
# Use different port
uvicorn main:app --reload --port 8001

# Or kill process on port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:8000 | xargs kill -9
```

### Issue: "Database is locked"
**Solution:**
```bash
# Close all connections and restart
rm students.db
python seed.py
uvicorn main:app --reload
```

### Issue: "CORS error from frontend"
**Solution:** Check `main.py` CORS configuration. Update `allow_origins` with your frontend URL:
```python
allow_origins=["http://localhost:3000"],  # Your frontend URL
```

## 🎯 Next Steps

1. **Test all endpoints** using Swagger UI at http://localhost:8000/docs
2. **Import Postman collection** for easier testing
3. **Connect your frontend** application
4. **Customize** the Student model for your needs
5. **Deploy** to a cloud platform

## 📚 Additional Resources

- Full documentation: See `README.md`
- API testing: Import `Student_API.postman_collection.json` to Postman
- Interactive docs: http://localhost:8000/docs

## 🎉 You're All Set!

Your Student Directory API is now running! Visit http://localhost:8000/docs to explore all endpoints.

---

**Need help?** Check the main README.md for detailed documentation.