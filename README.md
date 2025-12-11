## Reengineered POS System (Web-Based)

This folder contains a modern, web-based reimplementation of the legacy Java Point-of-Sale (POS) system found in the root project.

- **Legacy system**: Swing desktop app, file-based storage in `Database/*.txt`, business logic spread across UI and helper classes.
- **Reengineered system**: Web application with clear layering:
  - Presentation: Complete HTML/CSS/JS frontend + REST API endpoints.
  - Business Logic: Python services encapsulating POS workflows.
  - Data Access: SQLAlchemy ORM over a relational database (SQLite by default).

### Technology Choices

- **Language – Python**
  - Very fast to develop and refactor.
  - Large ecosystem for web (Flask/FastAPI/Django) and data migration scripts.
  - Easy to write clear, concise code suitable for teaching reengineering concepts.

- **Framework – Flask + SQLAlchemy**
  - Flask provides a lightweight, explicit MVC-ish structure that is easy to understand.
  - SQLAlchemy gives a clean ORM, repository-like data access layer, and portable schema definition.
  - Simpler than a full-stack framework (e.g., Django) for a course assignment while still supporting good architecture.

- **Database – SQLite (can be swapped for MySQL/PostgreSQL)**
  - File-based, zero-config for development.
  - Fully relational, supports normalization, foreign keys, and constraints.
  - Schema and models are written in a DB-agnostic style, so changing to MySQL/PostgreSQL mainly requires changing the DB URL.

### Architecture Overview

- `app/`
  - `models.py` – ORM models: `User`, `Employee`, `Item`, `Sale`, `SaleLine`, `Rental`, `Coupon`, `EmployeeLog`.
  - `schemas.py` – Pydantic-style request/response schemas (simple dataclasses).
  - `services.py` – Business logic for sales, rentals, returns, inventory updates.
  - `routes.py` – Flask blueprints exposing REST-like endpoints.
  - `db.py` – Database session setup and initialization helpers.
  - `__init__.py` – Flask app factory wiring everything together.
- `scripts/`
  - `migrate_from_txt.py` – Reads legacy `Database/*.txt` files and populates the new database schema.
- `templates/`
  - Complete HTML templates: Login, Dashboard, POS, Inventory, Employees, Sales.
- `static/`
  - Modern CSS styling and JavaScript for interactive UI.
- `app/frontend_routes.py`
  - Frontend route handlers with session management and role-based access.

This structure enforces:

- **Separation of concerns**:
  - Routes/controllers are thin and call services.
  - Services implement business rules and call models/repositories.
  - Models encapsulate persistence details.
- **Testability**:
  - Business logic in `services.py` can be unit-tested without HTTP or UI.
- **Maintainability**:
  - Centralized tax, discount, and inventory logic.
  - No direct file I/O in business logic; all data flows through the ORM.

### How This Maps to Reengineering Phases

- **Reverse Engineering**
  - Legacy Java classes such as `POSSystem`, `PointOfSale`, `Inventory`, `Item`, and the Swing interfaces were analyzed to recover:
    - Core entities: Employee, Item, Inventory, Sale, Rental, Return, Coupon, User (by phone).
    - Workflows: login, start sale/rental, enter items, apply coupon, compute totals, update inventory, handle returns.
    - Data structures: the structure of `Database/*.txt` files and their implicit relationships.

- **Code Restructuring**
  - Business logic that was spread across UI and helper classes is now captured in `services.py`.
  - Inventory updates, total calculations, and coupon logic are separated from any presentation concerns.
  - The Singleton-style `Inventory` and file-based utilities are replaced by ORM-backed models.

- **Data Restructuring**
  - The ad-hoc text “tables” in `Database/` are redesigned into a normalized relational schema (see `app/models.py` and `schema.sql`):
    - `users`, `employees`, `items`, `sales`, `sale_lines`, `rentals`, `returns`, `coupons`, `employee_logs`.
  - Migration script `scripts/migrate_from_txt.py` parses the original txt files and inserts cleaned data into the new schema.

- **Forward Engineering**
  - A complete Flask-based web application with:
    - Full-featured frontend (Login, Dashboard, POS, Inventory, Sales, Employee Management)
    - REST API endpoints for programmatic access
    - Session-based authentication
    - Role-based access control (Admin/Cashier)
    - Modern, responsive UI design
  - The application demonstrates improved architecture, maintainability, and user experience.

### How to Run (Development)

```bash
cd ReengineeredPOS
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Initialize database
flask --app app init-db

# (Optional) migrate legacy data from txt files
.\venv\Scripts\python.exe scripts/migrate_from_txt.py --legacy-root ".."


### With Custom Database URL
```powershell
.\venv\Scripts\python.exe scripts/migrate_from_txt.py --legacy-root ".." --db-url "sqlite:///pos.db"


### With Absolute Path
```powershell
.\venv\Scripts\python.exe scripts/migrate_from_txt.py --legacy-root "E:\Semester 7\Software Reengineering\Project\Point-of-Sale-System-master"


After migration, verify the data:

```powershell
.\venv\Scripts\python.exe verify_migration.py

# Run dev server
flask --app app run --debug


Then open `http://localhost:5000` in a browser.

**Login Credentials:**
- Admin: Username `110001`, Password `1`
- Cashier: Username `110002`, Password `lehigh2016`

See `FRONTEND_GUIDE.md` for detailed frontend documentation.

For the course report, this folder plus the migration script, SQL schema, and this README provide concrete evidence of:

- Improved architecture
- Better data quality and normalization
- Clearer, more maintainable code organization
- A working path from legacy desktop app to web-based POS.


