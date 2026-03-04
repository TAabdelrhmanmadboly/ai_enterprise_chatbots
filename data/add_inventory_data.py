"""Add more inventory data to the existing SQLite database."""

import sqlite3
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_PROJECT_ROOT))


def add_more_data(conn: sqlite3.Connection) -> None:
    """Insert additional inventory records."""
    cur = conn.cursor()
    today = date.today()
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

    # Additional Customers
    cur.executemany(
        """
        INSERT INTO Customers (CustomerCode, CustomerName, Email, Phone, BillingAddress1, BillingCity, BillingCountry, IsActive)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            ("CUST006", "Zeta Solutions", "zeta@example.com", "+1-555-0106", "100 Tech Blvd", "Seattle", "USA", 1),
            ("CUST007", "Omega Partners", "omega@example.com", "+1-555-0107", "200 Harbor Dr", "Boston", "USA", 1),
            ("CUST008", "Sigma Group", "sigma@example.com", "+1-555-0108", "300 Industrial Pkwy", "Detroit", "USA", 1),
            ("CUST009", "Theta Services", "theta@example.com", "+1-555-0109", "400 Commerce St", "Atlanta", "USA", 1),
            ("CUST010", "Phi Enterprises", "phi@example.com", "+1-555-0110", "500 Innovation Way", "San Francisco", "USA", 1),
        ],
    )

    # Additional Vendors
    cur.executemany(
        """
        INSERT INTO Vendors (VendorCode, VendorName, Email, Phone, AddressLine1, City, Country, IsActive)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            ("VEND005", "GlobalSupplies", "global@example.com", "+1-555-0205", "500 Import Rd", "Miami", "USA", 1),
            ("VEND006", "FastParts Inc", "fastparts@example.com", "+1-555-0206", "600 Speed Way", "Nashville", "USA", 1),
        ],
    )

    # Additional Sites
    cur.executemany(
        """
        INSERT INTO Sites (SiteCode, SiteName, AddressLine1, City, Country, TimeZone, IsActive)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [
            ("SITE04", "East Coast Hub", "800 Atlantic Ave", "Miami", "USA", "America/New_York", 1),
            ("SITE05", "Tech Campus", "900 Innovation Dr", "San Jose", "USA", "America/Los_Angeles", 1),
        ],
    )

    # Additional Locations (Sites 4 and 5)
    cur.executemany(
        """
        INSERT INTO Locations (SiteId, LocationCode, LocationName, ParentLocationId, IsActive)
        VALUES (?, ?, ?, ?, ?)
        """,
        [
            (4, "WH-MAIN", "Main Warehouse", None, 1),
            (4, "SHIPPING", "Shipping Dept", None, 1),
            (5, "LAB-A", "Research Lab A", None, 1),
            (5, "LAB-B", "Research Lab B", None, 1),
        ],
    )

    # Additional Items
    cur.executemany(
        """
        INSERT INTO Items (ItemCode, ItemName, Category, UnitOfMeasure, IsActive)
        VALUES (?, ?, ?, ?, ?)
        """,
        [
            ("ITEM007", "Keyboard Wireless", "Electronics", "EA", 1),
            ("ITEM008", "Mouse Ergonomic", "Electronics", "EA", 1),
            ("ITEM009", "Standing Desk", "Furniture", "EA", 1),
            ("ITEM010", "Headset Pro", "Electronics", "EA", 1),
            ("ITEM011", "Webcam HD", "Electronics", "EA", 1),
            ("ITEM012", "Notebooks Pack", "Office Supplies", "PK", 1),
        ],
    )

    # Additional Assets
    cur.executemany(
        """
        INSERT INTO Assets (AssetTag, AssetName, SiteId, LocationId, SerialNumber, Category, Status, Cost, PurchaseDate, VendorId)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            ("AST-006", "Laptop Mike", 1, 3, "SN-L003", "Electronics", "Active", 1299.99, "2024-06-10", 2),
            ("AST-007", "Laptop Sarah", 4, 7, "SN-L004", "Electronics", "Active", 1399.00, "2024-07-15", 2),
            ("AST-008", "Projector Epson", 5, 9, "SN-PRJ01", "Electronics", "Active", 899.00, "2024-08-01", 3),
            ("AST-009", "Conference Table", 1, 3, "TBL-001", "Furniture", "Active", 1200.00, "2024-03-20", 3),
            ("AST-010", "Security Camera", 2, 5, "CAM-001", "Electronics", "Active", 350.00, "2024-09-05", 5),
        ],
    )

    # Additional Bills
    cur.executemany(
        """
        INSERT INTO Bills (VendorId, BillNumber, BillDate, DueDate, TotalAmount, Currency, Status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (1, "BILL-2024-005", (today - timedelta(days=3)).isoformat(), (today + timedelta(days=27)).isoformat(), 3200.00, "USD", "Open"),
            (2, "BILL-2024-006", today.isoformat(), (today + timedelta(days=30)).isoformat(), 1550.00, "USD", "Open"),
            (5, "BILL-2024-007", (today - timedelta(days=1)).isoformat(), (today + timedelta(days=29)).isoformat(), 2100.00, "USD", "Open"),
        ],
    )

    # Additional Purchase Orders
    cur.executemany(
        """
        INSERT INTO PurchaseOrders (PONumber, VendorId, PODate, Status, SiteId)
        VALUES (?, ?, ?, ?, ?)
        """,
        [
            ("PO-2024-004", 2, (today - timedelta(days=5)).isoformat(), "Open", 4),
            ("PO-2024-005", 5, today.isoformat(), "Pending", 1),
            ("PO-2024-006", 3, (today - timedelta(days=2)).isoformat(), "Open", 5),
        ],
    )

    # Additional Purchase Order Lines (POs 4, 5, 6)
    cur.executemany(
        """
        INSERT INTO PurchaseOrderLines (POId, LineNumber, ItemId, ItemCode, Description, Quantity, UnitPrice)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (4, 1, 7, "ITEM007", "Keyboard Wireless", 20, 75.00),
            (4, 2, 8, "ITEM008", "Mouse Ergonomic", 20, 45.00),
            (5, 1, 10, "ITEM010", "Headset Pro", 15, 120.00),
            (5, 2, 11, "ITEM011", "Webcam HD", 10, 89.00),
            (6, 1, 9, "ITEM009", "Standing Desk", 5, 450.00),
        ],
    )

    # Additional Sales Orders
    cur.executemany(
        """
        INSERT INTO SalesOrders (SONumber, CustomerId, SODate, Status, SiteId)
        VALUES (?, ?, ?, ?, ?)
        """,
        [
            ("SO-2024-004", 4, (today - timedelta(days=2)).isoformat(), "Shipped", 1),
            ("SO-2024-005", 6, (today - timedelta(days=1)).isoformat(), "Open", 4),
            ("SO-2024-006", 7, today.isoformat(), "Pending", 1),
            ("SO-2024-007", 8, today.isoformat(), "Open", 5),
        ],
    )

    # Additional Sales Order Lines
    cur.executemany(
        """
        INSERT INTO SalesOrderLines (SOId, LineNumber, ItemId, ItemCode, Description, Quantity, UnitPrice)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (4, 1, 7, "ITEM007", "Keyboard Wireless", 10, 95.00),
            (4, 2, 8, "ITEM008", "Mouse Ergonomic", 10, 59.00),
            (5, 1, 10, "ITEM010", "Headset Pro", 5, 149.00),
            (6, 1, 2, "ITEM002", "Office Chair", 6, 249.00),
            (6, 2, 9, "ITEM009", "Standing Desk", 2, 599.00),
            (7, 1, 1, "ITEM001", "Laptop Pro 15", 3, 1399.00),
            (7, 2, 11, "ITEM011", "Webcam HD", 3, 109.00),
        ],
    )

    # Additional Asset Transactions
    cur.executemany(
        """
        INSERT INTO AssetTransactions (AssetId, FromLocationId, ToLocationId, TxnType, Quantity, TxnDate, Note)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (6, None, 3, "Receive", 1, now, "New laptop assignment"),
            (7, None, 10, "Receive", 1, now, "East coast office setup"),
            (8, None, 9, "Receive", 1, now, "Conference room equipment"),
            (9, None, 3, "Receive", 1, now, "Meeting room furniture"),
            (10, None, 5, "Receive", 1, now, "Warehouse security"),
        ],
    )

    conn.commit()


def main() -> None:
    """Add more data to the inventory database."""
    from shared.config import get_db_path

    db_path = get_db_path(_PROJECT_ROOT)

    if not db_path.exists():
        print(f"Database not found at {db_path}. Run python data/seed_data.py first.")
        sys.exit(1)

    conn = sqlite3.connect(str(db_path))
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        add_more_data(conn)
        print(f"Additional data added successfully to {db_path}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
