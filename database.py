import sqlite3 as sql
from pathlib import Path

DB_PATH = Path("lab_manager.db")

# Get a database connection
def get_connection():
    conn = sql.connect(DB_PATH)
    conn.row_factory = sql.Row
    return conn

# Initialize the database
def init_db():
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Experiments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Measurements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            experiment_id INTEGER NOT NULL,
            value REAL NOT NULL,
            unit TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (experiment_id)
                REFERENCES Experiments(id)
                ON DELETE CASCADE
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Equipment (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            model TEXT,
            calibration_date TEXT
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Usage (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            experiment_id INTEGER NOT NULL,
            equipment_id INTEGER NOT NULL,
            FOREIGN KEY (experiment_id)
                REFERENCES Experiments(id)
                ON DELETE CASCADE,
            FOREIGN KEY (equipment_id)
                REFERENCES Equipment(id)
                ON DELETE CASCADE
        )
        """)

        conn.commit()

# Add a new experiment
def add_experiment(name, date, description=""):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO Experiments (name, date, description) VALUES (?, ?, ?)",
            (name, date, description)
        )
        conn.commit()

# Fetch all experiments
def get_experiments():
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM Experiments ORDER BY date DESC"
        ).fetchall()

# Delete an experiment
def delete_experiment(exp_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM Experiments WHERE id = ?",
            (exp_id,)
        )
        conn.commit()

# Add a new measurement
def add_measurement(experiment_id, value, unit, timestamp):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO Measurements
            (experiment_id, value, unit, timestamp)
            VALUES (?, ?, ?, ?)
            """,
            (experiment_id, value, unit, timestamp)
        )
        conn.commit()

# Fetch all measurements for an experiment
def get_measurements(experiment_id):
    with get_connection() as conn:
        return conn.execute(
            """
            SELECT value, unit, timestamp
            FROM Measurements
            WHERE experiment_id = ?
            ORDER BY timestamp
            """,
            (experiment_id,)
        ).fetchall()

# Add a new piece of equipment
def add_equipment(name, model="", calibration_date=None):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO Equipment (name, model, calibration_date)
            VALUES (?, ?, ?)
            """,
            (name, model, calibration_date)
        )
        conn.commit()

# Fetch all equipment
def get_equipment():
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM Equipment"
        ).fetchall()

# Assign equipment to an experiment
def assign_equipment(experiment_id, equipment_id):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO Usage (experiment_id, equipment_id)
            VALUES (?, ?)
            """,
            (experiment_id, equipment_id)
        )
        conn.commit()


# Main function for testing
if __name__ == "__main__":
    init_db()
    add_experiment("Spin Coating Test", "2025-03-01", "Paint homogeneity")
    add_equipment("Stepper Motor", "NEMA 17", "2025-01-10")

    experiments = get_experiments()
    print(experiments)


# Append fake data
# import random
# from datetime import datetime, timedelta
# import math

# def seed_fake_data():
#     init_db()

#     experiments = [
#         ("Spin Coating Test", "2025-03-01", "Film thickness vs time"),
#         ("Thermal Stabilization", "2025-03-02", "Temperature settling"),
#         ("Voltage Ramp", "2025-03-03", "DAC output response"),
#     ]

#     # Insert experiments
#     for name, date, desc in experiments:
#         add_experiment(name, date, desc)

#     exps = get_experiments()

#     for exp in exps:
#         start_time = datetime.now()

#         for i in range(30):
#             t = start_time + timedelta(seconds=i * 5)

#             # --- Choose behavior by experiment name ---
#             if "Spin" in exp["name"]:
#                 # exponential convergence + noise
#                 value = 120 + 30 * math.exp(-i / 6) + random.gauss(0, 1)

#             elif "Thermal" in exp["name"]:
#                 # temperature rise to equilibrium
#                 value = 22 + 15 * (1 - math.exp(-i / 8)) + random.gauss(0, 0.3)

#             elif "Voltage" in exp["name"]:
#                 # linear ramp + noise
#                 value = 0.1 * i + random.gauss(0, 0.05)

#             else:
#                 value = random.random()

#             add_measurement(
#                 experiment_id=exp["id"],
#                 value=round(value, 3),
#                 unit="arb",
#                 timestamp=t.strftime("%H:%M:%S")
#             )

# if __name__ == "__main__":
#     seed_fake_data()