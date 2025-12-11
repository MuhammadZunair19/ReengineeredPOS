"""
Web UI Controllers (Presentation Layer)

This module defines web routes for the HTML user interface.
Implements the Controller part of MVC pattern for web pages.

Part of the Presentation Layer - handles HTTP requests and renders views.
"""

from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
from sqlalchemy import select, func

from ..data import db
from ..data.models import Item, Employee, Sale, SaleLine, Coupon
from ..business import services

frontend_bp = Blueprint("frontend", __name__)


@frontend_bp.route("/")
def index():
    """Redirect to login or dashboard based on session."""
    if "employee_id" in session:
        return redirect(url_for("frontend.dashboard"))
    return redirect(url_for("frontend.login"))


@frontend_bp.route("/login", methods=["GET", "POST"])
def login():
    """Employee login page."""
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        employee = db.session.scalar(select(Employee).where(Employee.username == username))
        if employee and employee.password_hash == password:
            session["employee_id"] = str(employee.id)  # Store as string for JSON compatibility
            session["employee_username"] = employee.username
            session["employee_name"] = employee.full_name
            session["employee_role"] = employee.role
            return redirect(url_for("frontend.dashboard"))
        else:
            return render_template("login.html", error="Invalid username or password")
    
    return render_template("login.html")


@frontend_bp.route("/logout")
def logout():
    """Logout and clear session."""
    session.clear()
    return redirect(url_for("frontend.login"))


@frontend_bp.route("/dashboard")
def dashboard():
    """Main dashboard."""
    if "employee_id" not in session:
        return redirect(url_for("frontend.login"))
    
    # Get statistics
    total_items = db.session.scalar(select(func.count(Item.id)))
    total_employees = db.session.scalar(select(func.count(Employee.id)))
    total_sales = db.session.scalar(select(func.count(Sale.id)).where(Sale.status == "COMPLETED"))
    
    # Recent sales
    recent_sales = db.session.scalars(
        select(Sale).order_by(Sale.created_at.desc()).limit(5)
    ).all()
    
    return render_template(
        "dashboard.html",
        employee_name=session.get("employee_name"),
        employee_role=session.get("employee_role"),
        total_items=total_items,
        total_employees=total_employees,
        total_sales=total_sales,
        recent_sales=recent_sales,
    )


@frontend_bp.route("/pos")
def pos():
    """Point of Sale interface."""
    if "employee_id" not in session:
        return redirect(url_for("frontend.login"))
    
    items = db.session.scalars(select(Item).where(Item.category == "SALE")).all()
    return render_template("pos.html", items=items)


@frontend_bp.route("/inventory")
def inventory():
    """Inventory management page."""
    if "employee_id" not in session:
        return redirect(url_for("frontend.login"))
    
    items = db.session.scalars(select(Item)).all()
    return render_template("inventory.html", items=items)


@frontend_bp.route("/employees")
def employees():
    """Employee management page (Admin only)."""
    if "employee_id" not in session:
        return redirect(url_for("frontend.login"))
    
    if session.get("employee_role") != "Admin":
        return redirect(url_for("frontend.dashboard"))
    
    employees = db.session.scalars(select(Employee)).all()
    return render_template("employees.html", employees=employees)


@frontend_bp.route("/sales")
def sales():
    """Sales history page."""
    if "employee_id" not in session:
        return redirect(url_for("frontend.login"))
    
    sales_list = db.session.scalars(
        select(Sale).order_by(Sale.created_at.desc()).limit(50)
    ).all()
    return render_template("sales.html", sales=sales_list)


