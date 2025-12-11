"""
Business Logic Services

This module contains all business logic for POS operations.
It implements the Service Layer pattern, encapsulating domain rules
and workflows independent of presentation and data access.

Part of the Business Logic Layer.
"""

from decimal import Decimal
from typing import List, Optional
from sqlalchemy import select

from ..data import db
from ..data.models import Item, Sale, SaleLine, Coupon, Rental, User


DEFAULT_TAX_RATE = Decimal("0.06")  # 6% as in legacy POS for PA


def create_sale(employee_id: int, coupon_code: Optional[str] = None) -> Sale:
    """Create a new sale transaction."""
    sale = Sale(employee_id=employee_id)

    if coupon_code:
        coupon = db.session.scalar(
            select(Coupon).where(Coupon.code == coupon_code, Coupon.is_active == True)
        )
        if coupon:
            sale.coupon = coupon

    db.session.add(sale)
    db.session.flush()
    return sale


def add_item_to_sale(sale: Sale, item_id: int, quantity: int) -> SaleLine:
    """Add an item to a sale transaction."""
    item = db.session.get(Item, item_id)
    if not item or item.quantity < quantity:
        raise ValueError("Item not found or insufficient stock")

    line_total = Decimal(str(item.price)) * quantity
    line = SaleLine(
        sale_id=sale.id,
        item_id=item.id,
        quantity=quantity,
        unit_price=item.price,
        line_total=line_total,
    )
    sale.subtotal = (sale.subtotal or 0) + line_total
    db.session.add(line)
    return line


def finalize_sale(sale: Sale, tax_rate: Decimal = DEFAULT_TAX_RATE) -> Sale:
    """Finalize a sale by calculating tax and applying discounts."""
    subtotal = Decimal(str(sale.subtotal or 0))
    tax = subtotal * tax_rate

    total = subtotal + tax
    if sale.coupon:
        discount_factor = (Decimal("100") - Decimal(str(sale.coupon.discount_percent or 0))) / Decimal(
            "100"
        )
        total = total * discount_factor

    sale.tax = tax
    sale.total = total
    sale.status = "COMPLETED"
    return sale


def adjust_inventory_for_sale_lines(lines: List[SaleLine]) -> None:
    """Adjust inventory quantities after a sale is finalized."""
    for line in lines:
        item = line.item
        item.quantity -= line.quantity
        if item.quantity < 0:
            raise ValueError("Inventory underflow for item {}".format(item.id))


def create_or_get_user_by_phone(phone: str) -> User:
    """Create a new user or retrieve existing user by phone number."""
    user = db.session.scalar(select(User).where(User.phone == phone))
    if user:
        return user
    user = User(phone=phone)
    db.session.add(user)
    db.session.flush()
    return user


def create_rental(user_phone: str, item_id: int) -> Rental:
    """Create a new rental transaction."""
    user = create_or_get_user_by_phone(user_phone)
    item = db.session.get(Item, item_id)
    if not item:
        raise ValueError("Rental item not found")
    rental = Rental(user_id=user.id, item_id=item.id)
    db.session.add(rental)
    return rental


def return_rental(rental_id: int) -> Rental:
    """Mark a rental as returned."""
    rental = db.session.get(Rental, rental_id)
    if not rental:
        raise ValueError("Rental not found")
    rental.is_returned = True
    return rental


