import bcrypt
# mongo_client.py
from dotenv import load_dotenv
import os
from pymongo import MongoClient
from typing import Optional, Dict


load_dotenv()
MONGO_URI = os.environ.get('MONGO_URI')
MONGO_DB = os.environ.get('MONGO_DB', 'Kivy')
MONGO_COLLECTION = os.environ.get('MONGO_COLLECTION', 'HeartPredictor')


client: Optional[MongoClient] = None
collection = None


if MONGO_URI:
	try:
		client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
		# try ping
		client.admin.command('ping')
		collection = client[MONGO_DB][MONGO_COLLECTION]
	except Exception as e:
		print(f"Could not connect to MongoDB: {e}")
		collection = None
def create_user(username: str, password: str, fullname: str = "", email: str = "") -> bool:
	if collection is None:
		return False
	if collection.find_one({"type": "user", "username": username}):
		return False
	hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
	user = {
		"type": "user",
		"username": username,
		"password": hashed,
		"fullname": fullname,
		"email": email,
		"created_at": str(os.times())
	}
	try:
		collection.insert_one(user)
		return True
	except Exception as e:
		print(f"Mongo user insert error: {e}")
		return False

def verify_user(username: str, password: str) -> bool:
	if collection is None:
		return False
	user = collection.find_one({"type": "user", "username": username})
	if not user:
		return False
	stored = user.get("password")
	if not stored:
		return False
	return bcrypt.checkpw(password.encode(), stored.encode())

def save_history(username: str, input_json: str, result_json: str):
	if collection is None:
		return False
	history = {
		"type": "history",
		"username": username,
		"input": input_json,
		"result": result_json,
		"created_at": str(os.times())
	}
	try:
		collection.insert_one(history)
		return True
	except Exception as e:
		print(f"Mongo history insert error: {e}")
		return False

def get_history(username: str):
	if collection is None:
		return []
	cursor = collection.find({"type": "history", "username": username}).sort("_id", -1)
	return [{"input": h.get("input"), "result": h.get("result"), "created_at": h.get("created_at")} for h in cursor]

def save_to_mongo(record: Dict):
	"""Save a record (dict) to the configured Mongo collection if available."""
	if collection is None:
		return False
	try:
		collection.insert_one(record)
		return True
	except Exception as e:
		print(f"Mongo insert error: {e}")
		return False