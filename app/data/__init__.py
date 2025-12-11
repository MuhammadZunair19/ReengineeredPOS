"""
Data Access Layer

This layer handles all database interactions and data persistence.
Implements the Repository pattern through SQLAlchemy ORM.

Components:
- models.py: ORM models (entities)
- db.py: Database configuration and session management
"""

from .db import db, init_db_command
from .models import (
    User,
    Employee,
    Item,
    Coupon,
    Sale,
    SaleLine,
    Rental,
    Return,
    EmployeeLog,
)

__all__ = [
    "db",
    "init_db_command",
    "User",
    "Employee",
    "Item",
    "Coupon",
    "Sale",
    "SaleLine",
    "Rental",
    "Return",
    "EmployeeLog",
]


