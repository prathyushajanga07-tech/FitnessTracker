import sqlite3

DB_NAME = "data/fitness.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)

    # Workout table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS workouts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        exercise TEXT,
        sets INTEGER,
        reps INTEGER,
        duration INTEGER,
        calories INTEGER,
        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Water table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS water(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        amount INTEGER,
        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Sleep table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sleep(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        hours REAL,
        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Weight table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS weight(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        weight REAL,
        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

# ---------------- WORKOUT FUNCTIONS ----------------

def add_workout(user_id, exercise, sets, reps, duration, calories):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO workouts
        (user_id, exercise, sets, reps, duration, calories)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, exercise, sets, reps, duration, calories))

    conn.commit()
    conn.close()


def get_workouts(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM workouts
        WHERE user_id = ?
        ORDER BY date DESC
    """, (user_id,))

    workouts = cursor.fetchall()

    conn.close()

    return workouts

def get_dashboard_stats(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*) as total_workouts,
               COALESCE(SUM(calories),0) as total_calories
        FROM workouts
        WHERE user_id=?
    """,(user_id,))

    stats = cursor.fetchone()

    conn.close()

    return stats

def add_water(user_id, amount):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO water(user_id, amount)
        VALUES(?, ?)
    """, (user_id, amount))

    conn.commit()
    conn.close()
def get_water(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM water
        WHERE user_id = ?
        ORDER BY date DESC
    """, (user_id,))

    water_logs = cursor.fetchall()

    conn.close()

    return water_logs
def get_total_water(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COALESCE(SUM(amount), 0) AS total_water
        FROM water
        WHERE user_id = ?
    """, (user_id,))

    total = cursor.fetchone()

    conn.close()

    return total

def add_sleep(user_id, hours):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO sleep(user_id, hours)
        VALUES(?, ?)
    """, (user_id, hours))

    conn.commit()
    conn.close()
    
def get_sleep(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM sleep
        WHERE user_id = ?
        ORDER BY date DESC
    """, (user_id,))

    sleep_logs = cursor.fetchall()

    conn.close()

    return sleep_logs   
def get_latest_sleep(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT hours
        FROM sleep
        WHERE user_id = ?
        ORDER BY date DESC
        LIMIT 1
    """, (user_id,))

    sleep = cursor.fetchone()

    conn.close()

    return sleep
def add_weight(user_id, weight):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO weight(user_id, weight)
        VALUES(?, ?)
    """, (user_id, weight))

    conn.commit()
    conn.close()
def get_weight(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM weight
        WHERE user_id = ?
        ORDER BY date DESC
    """, (user_id,))

    weight_logs = cursor.fetchall()

    conn.close()

    return weight_logs
def get_latest_weight(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT weight
        FROM weight
        WHERE user_id = ?
        ORDER BY date DESC
        LIMIT 1
    """, (user_id,))

    latest = cursor.fetchone()

    conn.close()

    return latest
def get_weight_history(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT date, weight
        FROM weight
        WHERE user_id = ?
        ORDER BY date
    """, (user_id,))

    data = cursor.fetchall()

    conn.close()

    return data    