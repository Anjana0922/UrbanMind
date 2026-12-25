
import sqlite3
from pathlib import Path

# Database file location
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "urbanmind.db"


# Establish database connection
def get_db_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


# Create initial database tables
def init_db():
    connection = get_db_connection()

    connection.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL CHECK (
                role IN (
                    'public_user',
                    'data_entry_officer',
                    'engineer',
                    'admin'
                )
            ),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS locations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            area_name TEXT NOT NULL,
            address TEXT,
            latitude REAL,
            longitude REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS infrastructure_assets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            asset_code TEXT UNIQUE NOT NULL,
            asset_type TEXT NOT NULL,
            asset_name TEXT,
            location_id INTEGER,
            status TEXT DEFAULT 'active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (location_id) REFERENCES locations(id)
        );

        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            asset_id INTEGER,
            location_id INTEGER,
            reported_by INTEGER,
            incident_type TEXT NOT NULL,
            description TEXT NOT NULL,
            incident_date DATE,
            status TEXT DEFAULT 'pending',
            source_type TEXT DEFAULT 'public_report',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (asset_id) REFERENCES infrastructure_assets(id),
            FOREIGN KEY (location_id) REFERENCES locations(id),
            FOREIGN KEY (reported_by) REFERENCES users(id)
        );

        CREATE TABLE IF NOT EXISTS repairs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            incident_id INTEGER NOT NULL,
            performed_by INTEGER,
            repair_date DATE,
            description TEXT NOT NULL,
            maintenance_cost REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (incident_id) REFERENCES incidents(id),
            FOREIGN KEY (performed_by) REFERENCES users(id)
        );
    """)

        # Add infrastructure_type to incidents table if it does not exist
    columns = {
        row["name"]
        for row in connection.execute("PRAGMA table_info(incidents)")
    }

    if "infrastructure_type" not in columns:
        connection.execute(
            "ALTER TABLE incidents ADD COLUMN infrastructure_type TEXT"
        )

    connection.commit()
    connection.close()


if __name__ == "__main__":
    init_db()
    print("UrbanMind database created successfully!")
