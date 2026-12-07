import sqlite3
import hashlib
import hmac
import os
import json
from config import MYSQL_CONFIG

# MySQL Connector Import
try:
    import mysql.connector
    MYSQL_AVAILABLE = True
except ImportError:
    MYSQL_AVAILABLE = False

DB_FILE = os.path.join(os.path.dirname(__file__), 'codepilot.db')

def get_mysql_connection():
    """Attempt to connect to MySQL server."""
    if not MYSQL_AVAILABLE:
        return None
    try:
        conn = mysql.connector.connect(
            host=MYSQL_CONFIG['host'],
            user=MYSQL_CONFIG['user'],
            password=MYSQL_CONFIG['password'],
            port=MYSQL_CONFIG['port']
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {MYSQL_CONFIG['database']}")
        cursor.close()
        conn.close()

        conn = mysql.connector.connect(
            host=MYSQL_CONFIG['host'],
            user=MYSQL_CONFIG['user'],
            password=MYSQL_CONFIG['password'],
            database=MYSQL_CONFIG['database'],
            port=MYSQL_CONFIG['port']
        )
        return conn
    except Exception:
        return None

def get_sqlite_connection():
    """Get SQLite database connection fallback."""
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def get_connection():
    """Returns an active connection and mode ('MySQL' or 'SQLite')."""
    mysql_conn = get_mysql_connection()
    if mysql_conn:
        return mysql_conn, 'MySQL'
    else:
        return get_sqlite_connection(), 'SQLite'

def init_db():
    """Initializes tables for users, chat history, and saved snippets."""
    conn, mode = get_connection()
    try:
        cursor = conn.cursor()
        if mode == 'MySQL':
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    full_name VARCHAR(200) NOT NULL,
                    username VARCHAR(100) NOT NULL UNIQUE,
                    email VARCHAR(255) NOT NULL UNIQUE,
                    password_hash VARCHAR(255) NOT NULL,
                    language VARCHAR(50) NOT NULL,
                    experience VARCHAR(100) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_history (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    prompt TEXT NOT NULL,
                    language VARCHAR(50),
                    difficulty VARCHAR(50),
                    agent1_json JSON,
                    agent2_json JSON,
                    agent3_json JSON,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS saved_snippets (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    title VARCHAR(200) NOT NULL,
                    language VARCHAR(50) NOT NULL,
                    code TEXT NOT NULL,
                    explanation TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
        else:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    full_name TEXT NOT NULL,
                    username TEXT NOT NULL UNIQUE,
                    email TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    language TEXT NOT NULL,
                    experience TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chat_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    prompt TEXT NOT NULL,
                    language TEXT,
                    difficulty TEXT,
                    agent1_json TEXT,
                    agent2_json TEXT,
                    agent3_json TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS saved_snippets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    language TEXT NOT NULL,
                    code TEXT NOT NULL,
                    explanation TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
        conn.commit()
    except Exception as e:
        print(f"Database init note: {e}")
    finally:
        conn.close()

def _hash_password(password):
    """Returns a salted password hash."""
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        'sha256', password.encode('utf-8'), salt, 600000
    )
    return f"{salt.hex()}${digest.hex()}"

def _verify_password(password, password_hash):
    """Checks a password against a stored salted hash."""
    try:
        salt_hex, digest_hex = password_hash.split('$', 1)
        salt = bytes.fromhex(salt_hex)
        expected_digest = bytes.fromhex(digest_hex)
    except (ValueError, TypeError):
        return False

    actual_digest = hashlib.pbkdf2_hmac(
        'sha256', password.encode('utf-8'), salt, 600000
    )
    return hmac.compare_digest(actual_digest, expected_digest)

def register_user(full_name, username, email, password, language, experience):
    """Creates a user account and returns (success, message)."""
    conn, mode = get_connection()
    try:
        cursor = conn.cursor()
        placeholder = '%s' if mode == 'MySQL' else '?'
        cursor.execute(
            f"SELECT id FROM users WHERE username = {placeholder} OR email = {placeholder}",
            (username, email)
        )
        if cursor.fetchone():
            return False, "Username or email is already registered."

        cursor.execute(
            f"""INSERT INTO users
                (full_name, username, email, password_hash, language, experience)
                VALUES ({placeholder}, {placeholder}, {placeholder},
                        {placeholder}, {placeholder}, {placeholder})""",
            (full_name, username, email, _hash_password(password), language, experience)
        )
        conn.commit()
        return True, "Account created successfully."
    except Exception as e:
        print(f"Error registering user: {e}")
        return False, "Unable to create account. Please try again."
    finally:
        conn.close()

def verify_user(identifier, password):
    """Validates a username/email and password, returning (success, user)."""
    conn, mode = get_connection()
    try:
        cursor = conn.cursor()
        placeholder = '%s' if mode == 'MySQL' else '?'
        cursor.execute(
            f"""SELECT id, full_name, username, email, password_hash, language, experience
                FROM users
                WHERE username = {placeholder} OR email = {placeholder}""",
            (identifier, identifier)
        )
        row = cursor.fetchone()
        if not row:
            return False, "Invalid username/email or password."

        if mode == 'MySQL':
            user_id, full_name, username, email, password_hash, language, experience = row
        else:
            user_id = row['id']
            full_name = row['full_name']
            username = row['username']
            email = row['email']
            password_hash = row['password_hash']
            language = row['language']
            experience = row['experience']

        if not _verify_password(password, password_hash):
            return False, "Invalid username/email or password."

        return True, {
            "id": user_id,
            "full_name": full_name,
            "username": username,
            "email": email,
            "language": language,
            "experience": experience
        }
    except Exception as e:
        print(f"Error verifying user: {e}")
        return False, "Unable to verify account. Please try again."
    finally:
        conn.close()

def save_chat_session(prompt, language, difficulty, agent1_res, agent2_res, agent3_res):
    """Saves a multi-agent chat session to database."""
    conn, mode = get_connection()
    try:
        cursor = conn.cursor()
        a1_str = json.dumps(agent1_res) if isinstance(agent1_res, dict) else agent1_res
        a2_str = json.dumps(agent2_res) if isinstance(agent2_res, dict) else agent2_res
        a3_str = json.dumps(agent3_res) if isinstance(agent3_res, dict) else agent3_res

        if mode == 'MySQL':
            query = """INSERT INTO chat_history (prompt, language, difficulty, agent1_json, agent2_json, agent3_json) 
                       VALUES (%s, %s, %s, %s, %s, %s)"""
            cursor.execute(query, (prompt, language, difficulty, a1_str, a2_str, a3_str))
        else:
            query = """INSERT INTO chat_history (prompt, language, difficulty, agent1_json, agent2_json, agent3_json) 
                       VALUES (?, ?, ?, ?, ?, ?)"""
            cursor.execute(query, (prompt, language, difficulty, a1_str, a2_str, a3_str))
        conn.commit()
        return True
    except Exception as e:
        print(f"Error saving chat session: {e}")
        return False
    finally:
        conn.close()

def get_recent_chats(limit=10):
    """Retrieves recent chat history."""
    conn, mode = get_connection()
    chats = []
    try:
        cursor = conn.cursor()
        if mode == 'MySQL':
            cursor.execute("SELECT id, prompt, language, difficulty, created_at FROM chat_history ORDER BY id DESC LIMIT %s", (limit,))
            rows = cursor.fetchall()
            for r in rows:
                chats.append({"id": r[0], "prompt": r[1], "language": r[2], "difficulty": r[3], "created_at": str(r[4])})
        else:
            cursor.execute("SELECT id, prompt, language, difficulty, created_at FROM chat_history ORDER BY id DESC LIMIT ?", (limit,))
            rows = cursor.fetchall()
            for r in rows:
                chats.append({"id": r["id"], "prompt": r["prompt"], "language": r["language"], "difficulty": r["difficulty"], "created_at": str(r["created_at"])})
    except Exception as e:
        print(f"Error fetching chats: {e}")
    finally:
        conn.close()
    return chats

# Initialize DB structure on import
init_db()
