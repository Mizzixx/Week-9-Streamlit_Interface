from .db import get_connection

def register_user(username, password):
    """Register a new user — returns (success: bool, message: str)"""
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
        return True, "Account created successfully!"

    except Exception as e:
        return False, f"Registration failed: {str(e)}"


def login_user(username, password):
    """Validate user credentials"""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM users WHERE username = ? AND password = ?",
        (username, password)
    )

    return cursor.fetchone() is not None
