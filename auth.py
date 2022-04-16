from werkzeug.security import generate_password_hash, check_password_hash
from models import get_db
def register(username, password):
    conn = get_db()
    conn.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, generate_password_hash(password)))
    conn.commit()
    conn.close()
def login(username, password):
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    conn.close()
    if user and check_password_hash(user[2], password):
        return user[0]
    return None
def logout(session):
    session.clear()
