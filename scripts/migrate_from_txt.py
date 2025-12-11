import argparse
import sys
from pathlib import Path

# Add parent directory to Python path so we can import 'app'
script_dir = Path(__file__).parent
project_root = script_dir.parent
sys.path.insert(0, str(project_root))

from app import create_app
from app.data import db
from app.data.models import Item, Employee, Coupon


def migrate_items(legacy_root: Path):
    item_file = legacy_root / "Point-of-Sale-System-master" / "Database" / "itemDatabase.txt"
    if not item_file.exists():
        raise SystemExit(f"itemDatabase.txt not found at {item_file}")

    print(f"Migrating items from {item_file}...")
    count = 0
    updated = 0
    created = 0
    with item_file.open() as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) != 4:
                continue
            item_id, name, price, qty = parts
            item_id_int = int(item_id)
            
            # Check if item already exists by ID
            existing_item = db.session.get(Item, item_id_int)
            if existing_item:
                # Update existing item
                existing_item.name = name
                existing_item.price = float(price)
                existing_item.quantity = int(qty)
                existing_item.category = "SALE"
                updated += 1
            else:
                # Create new item
                item = Item(
                    id=item_id_int,
                    name=name,
                    price=float(price),  # Ensure it's a float
                    quantity=int(qty),
                    category="SALE",
                )
                db.session.add(item)
                created += 1
            count += 1
    print(f"  [OK] Processed {count} items ({created} created, {updated} updated)")


def migrate_employees(legacy_root: Path):
    emp_file = legacy_root / "Point-of-Sale-System-master" / "Database" / "employeeDatabase.txt"
    if not emp_file.exists():
        print(f"  [WARNING] employeeDatabase.txt not found at {emp_file}, skipping...")
        return
    print(f"Migrating employees from {emp_file}...")
    count = 0
    updated = 0
    created = 0
    with emp_file.open() as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) < 5:
                continue
            username = parts[0]
            role = parts[1]
            full_name = f"{parts[2]} {parts[3]}"
            password = parts[4]
            
            # Check if employee already exists by username
            existing_emp = Employee.query.filter_by(username=username).first()
            if existing_emp:
                # Update existing employee
                existing_emp.role = role
                existing_emp.full_name = full_name
                existing_emp.password_hash = password
                updated += 1
            else:
                # Create new employee
                emp = Employee(
                    username=username,
                    role=role,
                    full_name=full_name,
                    password_hash=password,
                )
                db.session.add(emp)
                created += 1
            count += 1
    print(f"  [OK] Processed {count} employees ({created} created, {updated} updated)")


def migrate_coupons(legacy_root: Path):
    coupon_file = legacy_root / "Point-of-Sale-System-master" / "Database" / "couponNumber.txt"
    if not coupon_file.exists():
        print(f"  [WARNING] couponNumber.txt not found at {coupon_file}, skipping...")
        return
    print(f"Migrating coupons from {coupon_file}...")
    count = 0
    updated = 0
    created = 0
    with coupon_file.open() as f:
        for line in f:
            code = line.strip()
            if not code:
                continue
            
            # Check if coupon already exists by code
            existing_coupon = db.session.get(Coupon, code)
            if existing_coupon:
                # Update existing coupon (keep discount_percent if already set)
                if existing_coupon.discount_percent == 0:
                    existing_coupon.discount_percent = 10
                updated += 1
            else:
                # Create new coupon
                coupon = Coupon(code=code, discount_percent=10)  # example: 10% flat
                db.session.add(coupon)
                created += 1
            count += 1
    print(f"  [OK] Processed {count} coupons ({created} created, {updated} updated)")


def main():
    parser = argparse.ArgumentParser(description="Migrate legacy txt data into the new database.")
    parser.add_argument(
        "--legacy-root",
        type=Path,
        default=project_root.parent,  # Default to parent of ReengineeredPOS
        help="Path to the legacy project root (folder containing Point-of-Sale-System-master/Database).",
    )
    parser.add_argument(
        "--db-url",
        type=str,
        default=None,
        help="Database URL (e.g., 'sqlite:///pos.db' or 'sqlite:///instance/pos.db'). Defaults to Flask app config.",
    )
    args = parser.parse_args()

    print("=" * 60)
    print("Legacy Data Migration Script")
    print("=" * 60)
    print(f"Legacy root: {args.legacy_root}")
    
    app = create_app()
    
    # Override database URL if provided
    if args.db_url:
        app.config["SQLALCHEMY_DATABASE_URI"] = args.db_url
        print(f"Database URL: {args.db_url}")
    else:
        db_path = app.config.get("SQLALCHEMY_DATABASE_URI", "sqlite:///pos.db")
        print(f"Database: {db_path}")
    print()

    with app.app_context():
        try:
            migrate_items(args.legacy_root)
            migrate_employees(args.legacy_root)
            migrate_coupons(args.legacy_root)
            db.session.commit()
            print()
            print("=" * 60)
            print("[SUCCESS] Migration completed successfully!")
            print("=" * 60)
        except Exception as e:
            db.session.rollback()
            print()
            print("=" * 60)
            print(f"[ERROR] Migration failed: {e}")
            print("=" * 60)
            raise


if __name__ == "__main__":
    main()


