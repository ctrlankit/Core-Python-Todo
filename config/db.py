from pymongo import MongoClient
from dotenv import load_dotenv
import os

# Read the MongoDB URI from .env file
MONGO_URI = os.getenv("MONGO_URI")

# Create a connection
client = MongoClient(MONGO_URI)

# Choose the database (you can name it anything)
db = client["todo_app"]

print("MongoDB connected successfully!")