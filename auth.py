import bcrypt
from database import get_connection

# -----------------------------
# Signup Function
# -----------------------------
def signup(name, email, password):
    conn = get_connection()
    cursor = conn.cursor()

    # Check if email already exists
    cursor.execute("SELECT * FROM users WHERE email=?", (email,))
    if cursor.fetchone():
        conn.close()
        return False, "Email already exists!"

    hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    cursor.execute(
        "INSERT INTO users(name,email,password) VALUES(?,?,?)",
        (name, email, hashed_password)
    )

    conn.commit()
    conn.close()

    return True, "Account Created Successfully!"


# -----------------------------
# Login Function
# -----------------------------
def login(email, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        stored_password = user["password"]

        if bcrypt.checkpw(password.encode(), stored_password):
            return user

    return None