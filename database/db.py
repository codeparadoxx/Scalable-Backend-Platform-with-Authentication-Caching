from pymongo import MongoClient

MONGO_URL = "mongodb+srv://ranveer112:Ranveer%4012@backend.rn6axxc.mongodb.net/?retryWrites=true&w=majority&appName=backend"

client = MongoClient(MONGO_URL)
db = client["backend_platform"]

users_collection = db["users"]