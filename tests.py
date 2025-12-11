#!/usr/bin/env python
"""
Quick test script to verify the Flask app setup is correct.
Run this after setup to check if everything is working.
"""

import sys
import os


def test_imports():
    """Test if all required modules can be imported."""
    print("Testing imports...")
    try:
        from app import create_app  # noqa: F401
        from app.data import db  # noqa: F401
        from app.data.models import Item, Employee, Sale  # noqa: F401
        from app.business import services  # noqa: F401
        print("[OK] All imports successful")
        return True
    except ImportError as e:
        print(f"[ERROR] Import error: {e}")
        return False


def test_database_exists():
    """Check if database file exists."""
    print("\nTesting database...")
    db_path = "pos.db"
    if os.path.exists(db_path):
        print(f"[OK] Database file '{db_path}' exists")
        return True
    else:
        print(f"[ERROR] Database file '{db_path}' not found. Run 'flask init-db' first.")
        return False


def test_flask_app():
    """Test if Flask app can be created."""
    print("\nTesting Flask app creation...")
    try:
        from app import create_app

        app = create_app()
        with app.app_context():
            print("[OK] Flask app created successfully")
            print(f"  - Database URI: {app.config.get('SQLALCHEMY_DATABASE_URI')}")
            return True
    except Exception as e:  # pragma: no cover - diagnostic script
        print(f"[ERROR] Flask app creation failed: {e}")
        return False


def main():
    print("=" * 50)
    print("Reengineered POS System - Setup Test")
    print("=" * 50)
    print()

    results = []
    results.append(("Imports", test_imports()))
    results.append(("Database", test_database_exists()))
    results.append(("Flask App", test_flask_app()))

    print("\n" + "=" * 50)
    print("Test Results Summary")
    print("=" * 50)

    all_passed = True
    for name, passed in results:
        status = "[PASS]" if passed else "[FAIL]"
        print(f"{name:20} {status}")
        if not passed:
            all_passed = False

    print()
    if all_passed:
        print("[SUCCESS] All tests passed! Your setup is correct.")
        print("\nNext steps:")
        print("  1. Run 'flask run --debug' to start the server")
        print("  2. Open http://localhost:5000 in your browser")
    else:
        print("[WARNING] Some tests failed. Please check the errors above.")
        print("\nCommon fixes:")
        print("  - Make sure virtual environment is activated")
        print("  - Run 'pip install -r requirements.txt'")
        print("  - Run 'flask init-db' to create the database")

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python
"""
Quick test script to verify the Flask app setup is correct.
Run this after setup to check if everything is working.
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported."""
    print("Testing imports...")
    try:
        from app import create_app
        from app.data import db
        from app.data.models import Item, Employee, Sale
        from app.business import services
        print("[OK] All imports successful")
        return True
    except ImportError as e:
        print(f"[ERROR] Import error: {e}")
        return False

def test_database_exists():
    """Check if database file exists."""
    print("\nTesting database...")
    db_path = "pos.db"
    if os.path.exists(db_path):
        print(f"[OK] Database file '{db_path}' exists")
        return True
    else:
        print(f"[ERROR] Database file '{db_path}' not found. Run 'flask init-db' first.")
        return False

def test_flask_app():
    """Test if Flask app can be created."""
    print("\nTesting Flask app creation...")
    try:
        from app import create_app
        app = create_app()
        with app.app_context():
            print("[OK] Flask app created successfully")
            print(f"  - Database URI: {app.config.get('SQLALCHEMY_DATABASE_URI')}")
            return True
    except Exception as e:
        print(f"[ERROR] Flask app creation failed: {e}")
        return False

def main():
    print("=" * 50)
    print("Reengineered POS System - Setup Test")
    print("=" * 50)
    print()
    
    results = []
    results.append(("Imports", test_imports()))
    results.append(("Database", test_database_exists()))
    results.append(("Flask App", test_flask_app()))
    
    print("\n" + "=" * 50)
    print("Test Results Summary")
    print("=" * 50)
    
    all_passed = True
    for name, passed in results:
        status = "[PASS]" if passed else "[FAIL]"
        print(f"{name:20} {status}")
        if not passed:
            all_passed = False
    
    print()
    if all_passed:
        print("[SUCCESS] All tests passed! Your setup is correct.")
        print("\nNext steps:")
        print("  1. Run 'flask run --debug' to start the server")
        print("  2. Open http://localhost:5000 in your browser")
    else:
        print("[WARNING] Some tests failed. Please check the errors above.")
        print("\nCommon fixes:")
        print("  - Make sure virtual environment is activated")
        print("  - Run 'pip install -r requirements.txt'")
        print("  - Run 'flask init-db' to create the database")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())

