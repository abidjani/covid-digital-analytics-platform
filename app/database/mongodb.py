from pymongo import MongoClient
import os
from pymongo.errors import ConnectionFailure

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")

try:
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    client.admin.command("ping")
    print("✅ Connected to MongoDB")

    db = client["covid_dashboard"]
    comments_collection = db["comments"]

except ConnectionFailure:
    print(" Failed to connect to MongoDB")
    raise