# 🚀 How to Run the Reengineered POS System

## Prerequisites

- **Python 3.8 or higher** installed on your system
- **pip** (Python package installer)
- **Windows PowerShell** or **Command Prompt** (for Windows)

---

## Step-by-Step Setup Instructions

### **Step 1: Navigate to the ReengineeredPOS Folder**

Open PowerShell or Command Prompt and navigate to the project folder:

```powershell
cd "E:\Semester 7\Software Reengineering\Project\Point-of-Sale-System-master\ReengineeredPOS"
```

Or if you're already in the project root:

```powershell
cd ReengineeredPOS
```

---

### **Step 2: Create a Virtual Environment**

A virtual environment isolates project dependencies from your system Python:

```powershell
python -m venv venv
```

This creates a `venv` folder in your ReengineeredPOS directory.

---

### **Step 3: Activate the Virtual Environment**

**For Windows PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**For Windows Command Prompt (cmd):**
```cmd
venv\Scripts\activate.bat
```

**For Git Bash:**
```bash
source venv/Scripts/activate
```

You should see `(venv)` at the beginning of your command prompt, indicating the virtual environment is active.

**Note:** If PowerShell gives an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

### **Step 4: Install Required Dependencies**

With the virtual environment activated, install all required packages:

```powershell
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- SQLAlchemy (ORM)
- Flask-SQLAlchemy (Flask integration)
- python-dotenv (environment variables)

---

### **Step 5: Set Flask Application Environment Variable**

Set the Flask app environment variable so Flask knows which app to run:

**For Windows PowerShell:**
```powershell
$env:FLASK_APP="app"
```

**For Windows Command Prompt:**
```cmd
set FLASK_APP=app
```

**For Git Bash:**
```bash
export FLASK_APP=app
```

---

### **Step 6: Initialize the Database**

Create the database schema (tables) in SQLite:

```powershell
flask init-db
```

This creates a file called `pos.db` in your `ReengineeredPOS` folder with all the necessary tables (users, employees, items, sales, etc.).

**Expected output:**
```
Initialized the database.
```

---

### **Step 7: (Optional) Migrate Legacy Data from .txt Files**

Import data from the original `Database/*.txt` files into the new database:

```powershell
python scripts/migrate_from_txt.py --legacy-root "..\Point-of-Sale-System-master" --db-url "sqlite:///pos.db"
```

This will:
- Read `itemDatabase.txt` → populate `items` table
- Read `employeeDatabase.txt` → populate `employees` table
- Read `couponNumber.txt` → populate `coupons` table

**Note:** Adjust the `--legacy-root` path if your Database folder is in a different location.

---
### **Verify Migration**

Run this to confirm counts after migration:

```powershell
python verify_migration.py
```

### **Step 7b: (Optional) Run Setup Tests**

After the database is initialized (and optionally migrated), you can run a quick
setup test script to verify imports, database presence, and Flask app creation:

```powershell
python tests.py
```

If everything is correct, you will see:

- All sections marked as `[PASS]`
- A final line: `[SUCCESS] All tests passed! Your setup is correct.`

### **Step 8: Run the Development Server**

Start the Flask web server:

```powershell
flask run --debug
```

Or:

```powershell
flask run
```

**Expected output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

---

### **Step 9: Access the Application**

Open your web browser and navigate to:

```
http://127.0.0.1:5000
```

or

```
http://localhost:5000
```

You should see:
```
Reengineered POS System

Backend is running. Use /api endpoints or extend with templates.
```

---

## 🧪 Testing the API Endpoints

You can test the REST API using:

### **1. Using Browser (GET requests only)**

- **List all items:** `http://localhost:5000/api/items`
- **Get a specific item:** `http://localhost:5000/api/items/1000`

### **2. Using PowerShell (Invoke-WebRequest)**

**GET request:**
```powershell
Invoke-WebRequest -Uri "http://localhost:5000/api/items" | Select-Object -ExpandProperty Content
```

**POST request (create a sale):**
```powershell
$body = @{
    employee_id = "110002"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:5000/api/sales" -Method POST -Body $body -ContentType "application/json"
```

### **3. Using curl (if installed)**

```bash
curl http://localhost:5000/api/items
```

### **4. Using Postman or Insomnia**

Import the endpoints and test them with a GUI tool.

---

## 📋 Available API Endpoints

Based on the routes file, you should have:

- `GET /api/items` - List all items
- `GET /api/items/<id>` - Get specific item
- `POST /api/sales` - Create a new sale
- `POST /api/sales/<id>/lines` - Add item to sale
- `POST /api/sales/<id>/finalize` - Finalize sale and update inventory
- `GET /api/employees` - List employees
- `GET /api/coupons` - List coupons

---

## 🛑 Stopping the Server

Press `CTRL + C` in the terminal where Flask is running to stop the server.

---

## 🔄 Common Issues and Solutions

### **Issue 1: "flask: command not found"**

**Solution:** Make sure:
1. Virtual environment is activated (`(venv)` should appear)
2. Flask is installed: `pip install flask`
3. `FLASK_APP` environment variable is set: `$env:FLASK_APP="app"`

### **Issue 2: "ModuleNotFoundError: No module named 'app'"**

**Solution:** 
- Make sure you're in the `ReengineeredPOS` directory
- Check that `app/__init__.py` exists
- Set `FLASK_APP=app` (not `FLASK_APP=app.py`)

### **Issue 3: "Database is locked"**

**Solution:**
- Close any database viewers (DB Browser for SQLite, etc.)
- Make sure no other Flask instance is running
- Delete `pos.db` and run `flask init-db` again

### **Issue 4: Migration script can't find Database folder**

**Solution:**
- Check the path: `--legacy-root "..\Point-of-Sale-System-master"`
- Use absolute path if needed: `--legacy-root "E:\Semester 7\Software Reengineering\Project\Point-of-Sale-System-master\Point-of-Sale-System-master"`

### **Issue 5: PowerShell execution policy error**

**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 📁 Project Structure

```
ReengineeredPOS/
├── app/
│   ├── __init__.py      # Flask app factory
│   ├── db.py            # Database setup
│   ├── models.py        # SQLAlchemy models
│   ├── routes.py        # API endpoints
│   └── services.py      # Business logic
├── scripts/
│   └── migrate_from_txt.py  # Data migration script
├── venv/                # Virtual environment (created)
├── pos.db               # SQLite database (created after init-db)
├── requirements.txt     # Python dependencies
└── SETUP_GUIDE.md      # This file
```

---

## 🎯 Quick Start (All Commands at Once)

Copy and paste these commands one by one in PowerShell:

```powershell
# Navigate to folder
cd ReengineeredPOS

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Set Flask app
$env:FLASK_APP="app"

# Initialize database
flask init-db

# (Optional) Migrate legacy data
python scripts/migrate_from_txt.py --legacy-root "..\Point-of-Sale-System-master" --db-url "sqlite:///pos.db"

# Run server
flask run --debug
```

---

## 📚 Next Steps

1. **Test the API endpoints** using browser or Postman
2. **Extend the frontend** by adding HTML templates in `app/templates/`
3. **Add authentication** for employee login/logout
4. **Implement more features** like rental management, returns, reporting

---

## 💡 Tips

- Keep the terminal with `flask run` open while developing
- Use `--debug` mode for automatic reloading when you change code
- Check `pos.db` using DB Browser for SQLite to see your data
- Read `README.md` for architecture and technology choices

---

**Need Help?** Check the `README.md` file for more details about the architecture and design decisions.

