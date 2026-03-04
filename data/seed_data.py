"""Seed data generator for inventory SQLite database."""

import sqlite3
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

# Add project root to path
_PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_PROJECT_ROOT))




def init_schema(conn: sqlite3.Connection) -> None:
    """Create tables from schema.sql."""
    schema_path = Path(__file__).parent / "schema.sql"
    schema_sql = schema_path.read_text()
    conn.executescript(schema_sql)
    conn.commit()


def seed(conn: sqlite3.Connection) -> None:
    """Insert representative seed data."""
    cur = conn.cursor()

    # Customers
    cur.executemany(
        """
        INSERT OR IGNORE INTO Customers (CustomerCode, CustomerName, Email, Phone, BillingAddress1, BillingCity, BillingCountry, IsActive)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            ("CUST001", "Acme Corp", "acme@example.com", "+1-555-0101", "123 Main St", "New York", "USA", 1),
            ("CUST002", "Beta Industries", "beta@example.com", "+1-555-0102", "456 Oak Ave", "Chicago", "USA", 1),
            ("CUST003", "Gamma LLC", "gamma@example.com", "+1-555-0103", "789 Pine Rd", "Houston", "USA", 1),
            ("CUST004", "Delta Inc", "delta@example.com", "+1-555-0104", "321 Elm St", "Phoenix", "USA", 1),
            ("CUST005", "Epsilon Co", "epsilon@example.com", "+1-555-0105", "654 Cedar Ln", "Philadelphia", "USA", 0),
        ],
    )

    # Vendors
    cur.executemany(
        """
        INSERT OR IGNORE INTO Vendors (VendorCode, VendorName, Email, Phone, AddressLine1, City, Country, IsActive)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            ("VEND001", "SupplyCo", "supply@example.com", "+1-555-0201", "100 Warehouse Blvd", "Dallas", "USA", 1),
            ("VEND002", "TechVendor", "tech@example.com", "+1-555-0202", "200 Tech Park", "Austin", "USA", 1),
            ("VEND003", "OfficePro", "office@example.com", "+1-555-0203", "300 Business Dr", "Denver", "USA", 1),
            ("VEND004", "InactiveVendor", "inactive@example.com", "+1-555-0204", "999 Old St", "Nowhere", "USA", 0),
        ],
    )

    # Sites
    cur.executemany(
        """
        INSERT OR IGNORE INTO Sites (SiteCode, SiteName, AddressLine1, City, Country, TimeZone, IsActive)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [
            ("SITE01", "HQ", "500 Corporate Way", "New York", "USA", "America/New_York", 1),
            ("SITE02", "Warehouse West", "600 Storage Rd", "Los Angeles", "USA", "America/Los_Angeles", 1),
            ("SITE03", "Distribution Center", "700 Logistics Ave", "Chicago", "USA", "America/Chicago", 1),
        ],
    )

    # Locations (per site)
    cur.executemany(
        """
        INSERT OR IGNORE INTO Locations (SiteId, LocationCode, LocationName, ParentLocationId, IsActive)
        VALUES (?, ?, ?, ?, ?)
        """,
        [
            (1, "WH-A", "Warehouse A", None, 1),
            (1, "WH-B", "Warehouse B", None, 1),
            (1, "OFFICE", "Main Office", None, 1),
            (2, "BAY1", "Loading Bay 1", None, 1),
            (2, "BAY2", "Loading Bay 2", None, 1),
            (3, "DOCK-A", "Dock A", None, 1),
        ],
    )

    # Items
    cur.executemany(
        """
        INSERT OR IGNORE INTO Items (ItemCode, ItemName, Category, UnitOfMeasure, IsActive)
        VALUES (?, ?, ?, ?, ?)
        """,
        [
            ("ITEM001", "Laptop Pro 15", "Electronics", "EA", 1),
            ("ITEM002", "Office Chair", "Furniture", "EA", 1),
            ("ITEM003", "Monitor 27inch", "Electronics", "EA", 1),
            ("ITEM004", "Desk Stand", "Furniture", "EA", 1),
            ("ITEM005", "USB Hub", "Electronics", "EA", 1),
            ("ITEM006", "Discontinued Widget", "Misc", "EA", 0),
        ],
    )

    # Assets
    cur.executemany(
        """
        INSERT OR IGNORE INTO Assets (AssetTag, AssetName, SiteId, LocationId, SerialNumber, Category, Status, Cost, PurchaseDate, VendorId)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            ("AST-001", "Laptop John", 1, 3, "SN-L001", "Electronics", "Active", 1299.99, "2024-01-15", 2),
            ("AST-002", "Laptop Jane", 1, 3, "SN-L002", "Electronics", "Active", 1299.99, "2024-02-20", 2),
            ("AST-003", "Forklift #1", 2, 4, "FL-1001", "Equipment", "Active", 25000.00, "2023-06-01", 1),
            ("AST-004", "Old Server", 1, 1, "SRV-OLD", "Electronics", "Disposed", 5000.00, "2020-03-10", 2),
            ("AST-005", "Printer HP", 1, 3, "PRT-HP01", "Electronics", "Active", 399.00, "2024-05-01", 3),
        ],
    )

    # Bills
    today = date.today()
    cur.executemany(
        """
        INSERT OR IGNORE INTO Bills (VendorId, BillNumber, BillDate, DueDate, TotalAmount, Currency, Status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (1, "BILL-2024-001", (today - timedelta(days=30)).isoformat(), (today + timedelta(days=30)).isoformat(), 1500.00, "USD", "Open"),
            (1, "BILL-2024-002", (today - timedelta(days=15)).isoformat(), (today + timedelta(days=45)).isoformat(), 2300.50, "USD", "Paid"),
            (2, "BILL-2024-003", (today - timedelta(days=5)).isoformat(), (today + timedelta(days=25)).isoformat(), 899.99, "USD", "Open"),
            (3, "BILL-2024-004", today.isoformat(), (today + timedelta(days=60)).isoformat(), 450.00, "USD", "Open"),
        ],
    )

    # Purchase Orders
    cur.executemany(
        """
        INSERT OR IGNORE INTO PurchaseOrders (PONumber, VendorId, PODate, Status, SiteId)
        VALUES (?, ?, ?, ?, ?)
        """,
        [
            ("PO-2024-001", 1, (today - timedelta(days=20)).isoformat(), "Open", 1),
            ("PO-2024-002", 2, (today - timedelta(days=10)).isoformat(), "Received", 1),
            ("PO-2024-003", 3, today.isoformat(), "Open", 2),
        ],
    )

    # Purchase Order Lines
    cur.executemany(
        """
        INSERT OR IGNORE INTO PurchaseOrderLines (POId, LineNumber, ItemId, ItemCode, Description, Quantity, UnitPrice)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (1, 1, 1, "ITEM001", "Laptop Pro 15", 5, 1200.00),
            (1, 2, 3, "ITEM003", "Monitor 27inch", 5, 299.00),
            (2, 1, 2, "ITEM002", "Office Chair", 10, 199.00),
            (3, 1, 5, "ITEM005", "USB Hub", 25, 29.99),
        ],
    )

    # Sales Orders
    cur.executemany(
        """
        INSERT OR IGNORE INTO SalesOrders (SONumber, CustomerId, SODate, Status, SiteId)
        VALUES (?, ?, ?, ?, ?)
        """,
        [
            ("SO-2024-001", 1, (today - timedelta(days=15)).isoformat(), "Shipped", 1),
            ("SO-2024-002", 2, (today - timedelta(days=5)).isoformat(), "Open", 1),
            ("SO-2024-003", 3, today.isoformat(), "Open", 2),
        ],
    )

    # Sales Order Lines
    cur.executemany(
        """
        INSERT OR IGNORE INTO SalesOrderLines (SOId, LineNumber, ItemId, ItemCode, Description, Quantity, UnitPrice)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (1, 1, 1, "ITEM001", "Laptop Pro 15", 2, 1400.00),
            (1, 2, 3, "ITEM003", "Monitor 27inch", 2, 350.00),
            (2, 1, 2, "ITEM002", "Office Chair", 4, 249.00),
            (3, 1, 4, "ITEM004", "Desk Stand", 8, 79.00),
        ],
    )

    # Asset Transactions
    now = datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    cur.executemany(
        """
        INSERT OR IGNORE INTO AssetTransactions (AssetId, FromLocationId, ToLocationId, TxnType, Quantity, TxnDate, Note)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (1, None, 3, "Receive", 1, now, "Initial receive"),
            (2, None, 3, "Receive", 1, now, "Initial receive"),
            (3, None, 4, "Receive", 1, now, "Forklift delivery"),
            (5, None, 3, "Receive", 1, now, "Office printer"),
        ],
    )

    conn.commit()


def main() -> None:
    """Create schema and seed database."""
    from shared.config import get_db_path

    db_path = get_db_path(_PROJECT_ROOT)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        init_schema(conn)
        seed(conn)
        print(f"Database initialized and seeded at {db_path}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
