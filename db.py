
# db.py
import sqlite3
from datetime import datetime
from typing import List, Dict, Any

DB_PATH = 'user_data.db'

def init_db():
	conn = sqlite3.connect(DB_PATH)
	c = conn.cursor()
	c.execute('''CREATE TABLE IF NOT EXISTS users (
		username TEXT PRIMARY KEY,
		password TEXT,
		fullname TEXT,
		email TEXT,
		created_at TEXT
	)''')
	c.execute('''CREATE TABLE IF NOT EXISTS history (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		username TEXT,
		input_json TEXT,
		result_json TEXT,
		created_at TEXT
	)''')
	conn.commit()
	conn.close()

def create_user(username: str, password: str, fullname: str = "", email: str = "") -> bool:
	conn = sqlite3.connect(DB_PATH)
	c = conn.cursor()
	try:
		c.execute("INSERT INTO users (username, password, fullname, email, created_at) VALUES (?, ?, ?, ?, ?)",
				  (username, password, fullname, email, datetime.utcnow().isoformat()))
		conn.commit()
		return True
	except sqlite3.IntegrityError:
		return False
	finally:
		conn.close()

def verify_user(username: str, password: str) -> bool:
	conn = sqlite3.connect(DB_PATH)
	c = conn.cursor()
	c.execute("SELECT password FROM users WHERE username = ?", (username,))
	row = c.fetchone()
	conn.close()
	if not row:
		return False
	stored = row[0]
	return stored == password

def save_history(username: str, input_json: str, result_json: str):
	conn = sqlite3.connect(DB_PATH)
	c = conn.cursor()
	c.execute("INSERT INTO history (username, input_json, result_json, created_at) VALUES (?, ?, ?, ?)",
			  (username, input_json, result_json, datetime.utcnow().isoformat()))
	conn.commit()
	conn.close()

def get_history(username: str) -> List[Dict[str, Any]]:
	conn = sqlite3.connect(DB_PATH)
	c = conn.cursor()
	c.execute("SELECT id, input_json, result_json, created_at FROM history WHERE username = ? ORDER BY id DESC", (username,))
	rows = c.fetchall()
	conn.close()
	out = []
	for r in rows:
		out.append({"id": r[0], "input": r[1], "result": r[2], "created_at": r[3]})
	return out

def update_profile(username: str, fullname: str, email: str):
	conn = sqlite3.connect(DB_PATH)
	c = conn.cursor()
	c.execute("UPDATE users SET fullname = ?, email = ? WHERE username = ?", (fullname, email, username))
	conn.commit()
	conn.close()

def get_profile(username: str):
	conn = sqlite3.connect(DB_PATH)
	c = conn.cursor()
	c.execute("SELECT username, fullname, email, created_at FROM users WHERE username = ?", (username,))
	row = c.fetchone()
	conn.close()
	if not row:
		return None
	return {"username": row[0], "fullname": row[1], "email": row[2], "created_at": row[3]}

# initialize on import
init_db()