"""
REST API Controllers (Presentation Layer)

This module defines REST API endpoints for programmatic access.
Implements the Controller part of MVC pattern for API clients.

Part of the Presentation Layer - handles HTTP requests/responses.
"""

from flask import Blueprint, jsonify, request
from sqlalchemy import select

from ..data import db
from ..data.models import Item, Sale, SaleLine, Employee
from ..business import services

bp = Blueprint("api", __name__)


@bp.get("/items")
def list_items():
    """Get all items."""
    items = db.session.scalars(select(Item)).all()
    return jsonify(
        [
            {
                "id": i.id,
                "name": i.name,
                "price": float(i.price),
                "quantity": i.quantity,
                "category": i.category,
            }
            for i in items
        ]
    )


@bp.post("/sales")
def create_sale():
    """Create a new sale transaction."""
    data = request.get_json() or {}
    employee_id = data.get("employee_id")
    coupon_code = data.get("coupon_code")

    if not employee_id:
        return jsonify({"error": "employee_id is required"}), 400

    # Handle both username and ID
    # Try to find employee by username first, then by ID
    employee = db.session.scalar(select(Employee).where(Employee.username == str(employee_id)))
    if not employee:
        try:
            employee = db.session.get(Employee, int(employee_id))
        except (ValueError, TypeError):
            pass
    
    if not employee:
        return jsonify({"error": "Employee not found"}), 404

    sale = services.create_sale(employee_id=employee.id, coupon_code=coupon_code)
    db.session.commit()
    return jsonify({"sale_id": sale.id}), 201


@bp.post("/sales/<int:sale_id>/lines")
def add_sale_line(sale_id: int):
    """Add an item to a sale."""
    sale = db.session.get(Sale, sale_id)
    if not sale:
        return jsonify({"error": "Sale not found"}), 404
    data = request.get_json() or {}
    item_id = data.get("item_id")
    quantity = data.get("quantity", 1)

    if not item_id:
        return jsonify({"error": "item_id is required"}), 400

    try:
        line = services.add_item_to_sale(sale, item_id=item_id, quantity=quantity)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    db.session.commit()
    return jsonify({"line_id": line.id}), 201


@bp.post("/sales/<int:sale_id>/finalize")
def finalize_sale(sale_id: int):
    """Finalize a sale transaction."""
    sale = db.session.get(Sale, sale_id)
    if not sale:
        return jsonify({"error": "Sale not found"}), 404
    
    services.finalize_sale(sale)
    services.adjust_inventory_for_sale_lines(sale.lines)
    db.session.commit()
    return jsonify(
        {
            "sale_id": sale.id,
            "subtotal": float(sale.subtotal or 0),
            "tax": float(sale.tax or 0),
            "total": float(sale.total or 0),
            "status": sale.status,
        }
    )


@bp.get("/sales/<int:sale_id>/details")
def get_sale_details(sale_id: int):
    """Get detailed information about a sale including all line items."""
    sale = db.session.get(Sale, sale_id)
    if not sale:
        return jsonify({"error": "Sale not found"}), 404
    
    # Get employee name
    employee_name = "Unknown"
    if sale.employee:
        employee_name = sale.employee.full_name
    
    # Get line items
    lines = db.session.scalars(
        select(SaleLine).where(SaleLine.sale_id == sale_id)
    ).all()
    
    items = [
        {
            "name": line.item.name if line.item else "Unknown Item",
            "quantity": line.quantity,
            "unit_price": float(line.unit_price or 0),
            "line_total": float(line.line_total or 0),
        }
        for line in lines
    ]
    
    return jsonify({
        "sale_id": sale.id,
        "date": sale.created_at.strftime("%Y-%m-%d %H:%M:%S") if sale.created_at else None,
        "status": sale.status,
        "employee_name": employee_name,
        "coupon_code": sale.coupon.code if sale.coupon else None,
        "discount_percent": float(sale.coupon.discount_percent) if sale.coupon else 0,
        "subtotal": float(sale.subtotal or 0),
        "tax": float(sale.tax or 0),
        "total": float(sale.total or 0),
        "items": items,
    })


@bp.post("/employees/update")
def update_employee():
    """Update employee information."""
    data = request.get_json() or {}
    username = data.get("username")
    
    if not username:
        return jsonify({"error": "username is required"}), 400
    
    employee = db.session.scalar(select(Employee).where(Employee.username == username))
    if not employee:
        return jsonify({"error": "Employee not found"}), 404
    
    # Update fields
    if "full_name" in data:
        employee.full_name = data["full_name"]
    if "role" in data:
        employee.role = data["role"]
    if "password" in data and data["password"]:
        employee.password_hash = data["password"]
    
    db.session.commit()
    return jsonify({"message": "Employee updated successfully", "username": employee.username})


