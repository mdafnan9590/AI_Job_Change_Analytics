
import csv
import getpass
from decimal import Decimal
from pathlib import Path

import mysql.connector

# Find project directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# CSV file location
CSV_FILE = PROJECT_DIR / "data" / "processed" / "cleaned_hr_data.csv"

# MySQL configuration
DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "database": "hr_analytics"
}

# Table columns in the exact CSV order
COLUMNS = [
    "enrollee_id",
    "city",
    "city_development_index",
    "gender",
    "relevent_experience",
    "enrolled_university",
    "education_level",
    "major_discipline",
    "experience",
    "company_size",
    "company_type",
    "last_new_job",
    "training_hours",
    "target"
]

BATCH_SIZE = 1000


def import_hr_data():

    connection = None
    cursor = None

    try:
        # Check CSV file
        if not CSV_FILE.exists():
            raise FileNotFoundError(f"CSV file not found: {CSV_FILE}")

        print("CSV file found successfully!")

        # Ask for MySQL password without displaying it
        password = getpass.getpass("Enter MySQL root password: ")

        # Connect to MySQL
        connection = mysql.connector.connect(
            **DB_CONFIG,
            password=password
        )

        cursor = connection.cursor()

        print("Connected to MySQL successfully!")

        # Check existing records to prevent duplicate imports
        cursor.execute("SELECT COUNT(*) FROM hr_employees")
        existing_count = cursor.fetchone()[0]

        if existing_count > 0:
            print(f"Import stopped: Table already contains {existing_count} records.")
            print("No new records were inserted.")
            return

        # Prepare INSERT query
        column_names = ", ".join(f"`{col}`" for col in COLUMNS)
        placeholders = ", ".join(["%s"] * len(COLUMNS))

        insert_query = (
            f"INSERT INTO hr_employees ({column_names}) "
            f"VALUES ({placeholders})"
        )

        batch = []
        total_inserted = 0

        # Read CSV and insert records in batches
        with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:

            reader = csv.DictReader(file)

            if reader.fieldnames != COLUMNS:
                raise ValueError(
                    f"CSV columns do not match expected columns.\n"
                    f"Found: {reader.fieldnames}"
                )

            for row in reader:

                record = tuple(
                    (
                        int(row["enrollee_id"])
                        if col == "enrollee_id"
                        else Decimal(row[col])
                        if col == "city_development_index"
                        else int(row[col])
                        if col in ("training_hours", "target")
                        else row[col] if row[col] != "" else None
                    )
                    for col in COLUMNS
                )

                batch.append(record)

                if len(batch) >= BATCH_SIZE:
                    cursor.executemany(insert_query, batch)
                    total_inserted += len(batch)
                    batch.clear()

            # Insert remaining records
            if batch:
                cursor.executemany(insert_query, batch)
                total_inserted += len(batch)

        # Commit all records
        connection.commit()

        # Verify database record count
        cursor.execute("SELECT COUNT(*) FROM hr_employees")
        database_count = cursor.fetchone()[0]

        print("\n========== IMPORT RESULTS ==========")
        print("Records inserted:", total_inserted)
        print("Records in database:", database_count)

        if total_inserted == database_count:
            print("SUCCESS: HR data imported and verified!")
        else:
            print("WARNING: Record counts do not match.")

    except Exception as error:

        if connection and connection.is_connected():
            connection.rollback()

        print("\nIMPORT FAILED!")
        print("Error:", error)

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

        print("\nMySQL connection closed.")


if __name__ == "__main__":
    import_hr_data()
