#!/usr/bin/env python
"""Quick script to verify migrated data in the database."""

import sys
from pathlib import Path

# Add parent directory to Python path
script_dir = Path(__file__).parent
sys.path.insert(0, str(script_dir))

from app import create_app
from app.data import db
from app.data.models import Item, Employee, Coupon
from sqlalchemy import select, func

app = create_app()
with app.app_context():
    items_count = db.session.scalar(select(func.count(Item.id)))
    employees_count = db.session.scalar(select(func.count(Employee.id)))
    coupons_count = db.session.scalar(select(func.count(Coupon.code)))
    
    print("=" * 60)
    print("Migration Verification")
    print("=" * 60)
    print(f"Items in database: {items_count}")
    print(f"Employees in database: {employees_count}")
    print(f"Coupons in database: {coupons_count}")
    print()
    
    # Expected values
    expected_items = 101
    expected_employees = 12
    expected_coupons = 200
    
    # Verification status
    items_ok = items_count == expected_items
    employees_ok = employees_count == expected_employees
    coupons_ok = coupons_count == expected_coupons
    
    print("Verification Status:")
    print(f"  Items: {'[PASS]' if items_ok else '[FAIL]'} (Expected: {expected_items}, Found: {items_count})")
    print(f"  Employees: {'[PASS]' if employees_ok else '[FAIL]'} (Expected: {expected_employees}, Found: {employees_count})")
    print(f"  Coupons: {'[PASS]' if coupons_ok else '[FAIL]'} (Expected: {expected_coupons}, Found: {coupons_count})")
    print()
    
    # Sample data
    print("Sample Data:")
    if items_count > 0:
        sample_item = db.session.scalar(select(Item).limit(1))
        print(f"  Item: ID={sample_item.id}, Name={sample_item.name}, Price=${sample_item.price}, Qty={sample_item.quantity}")
    
    if employees_count > 0:
        sample_emp = db.session.scalar(select(Employee).limit(1))
        print(f"  Employee: {sample_emp.username} ({sample_emp.role}) - {sample_emp.full_name}")
    
    if coupons_count > 0:
        sample_coupon = db.session.scalar(select(Coupon).limit(1))
        print(f"  Coupon: {sample_coupon.code} ({sample_coupon.discount_percent}% discount)")
    
    print()
    print("=" * 60)
    if items_ok and employees_ok and coupons_ok:
        print("[SUCCESS] All data verified correctly!")
    else:
        print("[WARNING] Some data counts don't match expected values.")
        print("         Run migration script: python scripts/migrate_from_txt.py --legacy-root \"..\"")
    print("=" * 60)

