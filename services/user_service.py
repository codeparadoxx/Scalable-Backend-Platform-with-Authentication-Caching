from database.db import users_collection
from utils.hash import hash_password, verify_password

def create_user(data):
    data["password"] = hash_password(data["password"])
    user = users_collection.insert_one(data)
    return str(user.inserted_id)

def get_user_by_email(email):
    return users_collection.find_one({"email": email})

def login_user(email, password):
    user = users_collection.find_one({"email": email})
    
    if not user:
        return None
    
    if not verify_password(password, user["password"]):
        return None
    
    return user