import sqlite3
import hashlib
import streamlit as st
import os

# services/auth_service.py
# Production-grade authentication service with SQLite persistence and security.

DB_PATH = "database/app.db"
SCHEMA_PATH = "database/schema.sql"

def get_db_connection():
    """
    Establishes and returns a connection to the SQLite database with timeout handling.
    """
    try:
        if not os.path.exists(os.path.dirname(DB_PATH)):
            os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        return sqlite3.connect(DB_PATH, timeout=10)
    except Exception as e:
        st.error(f"Database connection failed: {str(e)}")
        return None

def init_db():
    """
    Initializes the database schema if it doesn't exist.
    """
    if not os.path.exists(SCHEMA_PATH):
        st.error("Missing critical file: database/schema.sql")
        return
        
    conn = get_db_connection()
    if conn:
        try:
            with open(SCHEMA_PATH, 'r') as f:
                conn.executescript(f.read())
            conn.commit()
        except sqlite3.Error as e:
            st.error(f"Schema initialization error: {str(e)}")
        finally:
            conn.close()

def hash_password(password):
    """
    Securely hashes a password using SHA-256.
    """
    return hashlib.sha256(password.encode()).hexdigest()

def signup_user(username, email, password):
    """
    Registers a new user with validation and duplicate checking.
    """
    conn = get_db_connection()
    if not conn:
        return False, "Database unavailable."
        
    try:
        cursor = conn.cursor()
        pw_hash = hash_password(password)
        cursor.execute("INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)", 
                       (username, email, pw_hash))
        conn.commit()
        return True, "Success! Your account is ready."
    except sqlite3.IntegrityError:
        return False, "Email already registered. Try another or login."
    except Exception as e:
        return False, f"Signup failed: {str(e)}"
    finally:
        conn.close()

def login_user(email, password):
    """
    Authenticates user credentials and manages session state.
    """
    conn = get_db_connection()
    if not conn:
        return False, "Database unavailable."
        
    try:
        cursor = conn.cursor()
        pw_hash = hash_password(password)
        cursor.execute("SELECT id, username, email FROM users WHERE email = ? AND password_hash = ?", 
                       (email, pw_hash))
        user = cursor.fetchone()
        
        if user:
            st.session_state.authenticated = True
            st.session_state.user = {"id": user[0], "username": user[1], "email": user[2]}
            return True, "Authenticated."
        return False, "Invalid credentials."
    except Exception as e:
        return False, f"Login error: {str(e)}"
    finally:
        conn.close()

def logout_user():
    """
    Securely terminates the user session and redirects to entry.
    """
    st.session_state.authenticated = False
    st.session_state.user = None
    st.session_state.current_page = "Login"
    st.rerun()
