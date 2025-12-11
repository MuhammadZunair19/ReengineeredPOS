"""
ORM Models (Data Access Layer)

This module defines all database models using SQLAlchemy ORM.
These models represent the entities in the database schema.

Part of the Data Access Layer - implements the Repository pattern.
"""

from datetime import datetime, date

from .db import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    phone = db.Column(db.String(20), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    rentals = db.relationship("Rental", back_populates="user")


class Employee(db.Model):
    __tablename__ = "employees"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(32), unique=True, nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(16), nullable=False)  # Admin, Cashier
    password_hash = db.Column(db.String(255), nullable=False)

    sales = db.relationship("Sale", back_populates="employee")
    logs = db.relationship("EmployeeLog", back_populates="employee")


class Item(db.Model):
    __tablename__ = "items"

    id = db.Column(db.Integer, primary_key=True)  # corresponds to itemID in txt
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=0)
    category = db.Column(db.String(16), nullable=False)  # SALE or RENTAL

    sale_lines = db.relationship("SaleLine", back_populates="item")
    rentals = db.relationship("Rental", back_populates="item")


class Coupon(db.Model):
    __tablename__ = "coupons"

    code = db.Column(db.String(16), primary_key=True)
    discount_percent = db.Column(db.Numeric(5, 2), default=0)  # 0-100
    is_active = db.Column(db.Boolean, default=True)

    sales = db.relationship("Sale", back_populates="coupon")


class Sale(db.Model):
    __tablename__ = "sales"

    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"))
    subtotal = db.Column(db.Numeric(10, 2), default=0)
    tax = db.Column(db.Numeric(10, 2), default=0)
    total = db.Column(db.Numeric(10, 2), default=0)
    coupon_code = db.Column(db.String(16), db.ForeignKey("coupons.code"))
    status = db.Column(db.String(16), default="COMPLETED")  # COMPLETED, VOIDED, RETURNED

    employee = db.relationship("Employee", back_populates="sales")
    coupon = db.relationship("Coupon", back_populates="sales")
    lines = db.relationship("SaleLine", back_populates="sale", cascade="all, delete-orphan")
    returns = db.relationship("Return", back_populates="sale")


class SaleLine(db.Model):
    __tablename__ = "sale_lines"

    id = db.Column(db.Integer, primary_key=True)
    sale_id = db.Column(db.Integer, db.ForeignKey("sales.id"), nullable=False)
    item_id = db.Column(db.Integer, db.ForeignKey("items.id"), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Numeric(10, 2), nullable=False)
    line_total = db.Column(db.Numeric(10, 2), nullable=False)

    sale = db.relationship("Sale", back_populates="lines")
    item = db.relationship("Item", back_populates="sale_lines")


class Rental(db.Model):
    __tablename__ = "rentals"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    item_id = db.Column(db.Integer, db.ForeignKey("items.id"), nullable=False)
    rented_at = db.Column(db.Date, default=date.today)
    returned_at = db.Column(db.Date, nullable=True)
    is_returned = db.Column(db.Boolean, default=False)

    user = db.relationship("User", back_populates="rentals")
    item = db.relationship("Item", back_populates="rentals")


class Return(db.Model):
    __tablename__ = "returns"

    id = db.Column(db.Integer, primary_key=True)
    sale_id = db.Column(db.Integer, db.ForeignKey("sales.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    sale = db.relationship("Sale", back_populates="returns")


class EmployeeLog(db.Model):
    __tablename__ = "employee_logs"

    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)
    action = db.Column(db.String(32), nullable=False)  # LOGIN, LOGOUT
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    employee = db.relationship("Employee", back_populates="logs")


