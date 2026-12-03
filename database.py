import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).parent / "cybersaarthi.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def convert_to_text(value):
    """Convert AI list responses into readable database text."""
    if isinstance(value, list):
        return "\n".join(str(item) for item in value)

    if value is None:
        return ""

    return str(value)


def initialize_database():
    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS incidents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                incident_text TEXT NOT NULL,
                scam_type TEXT,
                risk_level TEXT,
                explanation TEXT,
                safety_steps TEXT,
                complaint_draft TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Safely upgrade existing databases without deleting records.
        existing_columns = {
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(incidents)"
            ).fetchall()
        }

        new_columns = {
            "warning_signs": "TEXT DEFAULT ''",
            "evidence_to_preserve": "TEXT DEFAULT ''",
            "reporting_checklist": "TEXT DEFAULT ''"
        }

        for column_name, column_type in new_columns.items():
            if column_name not in existing_columns:
                connection.execute(
                    f"ALTER TABLE incidents ADD COLUMN "
                    f"{column_name} {column_type}"
                )


def save_incident(incident_text, analysis):

    with get_connection() as connection:

        cursor = connection.execute("""
            INSERT INTO incidents (
                incident_text,
                scam_type,
                risk_level,
                explanation,
                warning_signs,
                safety_steps,
                evidence_to_preserve,
                reporting_checklist,
                complaint_draft
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            incident_text,
            str(analysis.get("scam_type", "Unknown")),
            str(analysis.get("risk_level", "Unknown")),
            str(analysis.get("explanation", "")),
            convert_to_text(analysis.get("warning_signs", [])),
            convert_to_text(analysis.get("safety_steps", [])),
            convert_to_text(analysis.get("evidence_to_preserve", [])),
            convert_to_text(analysis.get("reporting_checklist", [])),
            str(analysis.get("complaint_draft", ""))
        ))

        return cursor.lastrowid


def get_incidents():
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM incidents ORDER BY created_at DESC"
        ).fetchall()