"""
Business Logic Layer

This layer contains all business logic and domain rules.
It is independent of presentation and data access concerns.

Components:
- services.py: Business logic services for POS operations
"""

from .services import (
    create_sale,
    add_item_to_sale,
    finalize_sale,
    adjust_inventory_for_sale_lines,
    create_or_get_user_by_phone,
    create_rental,
    return_rental,
    DEFAULT_TAX_RATE,
)

__all__ = [
    "create_sale",
    "add_item_to_sale",
    "finalize_sale",
    "adjust_inventory_for_sale_lines",
    "create_or_get_user_by_phone",
    "create_rental",
    "return_rental",
    "DEFAULT_TAX_RATE",
]


