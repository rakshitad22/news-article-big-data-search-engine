import os
from typing import Tuple
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.database import Database
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

# Load environment variables
load_dotenv()

# Check Streamlit secrets first for cloud deployment, fallback to os.getenv
try:
    import streamlit as st
    MONGODB_URI = st.secrets.get("MONGODB_URI", os.getenv("MONGODB_URI", "mongodb://localhost:27017/"))
    DB_NAME = st.secrets.get("DB_NAME", os.getenv("DB_NAME", "news_big_data"))
    COLLECTION_NAME = st.secrets.get("COLLECTION_NAME", os.getenv("COLLECTION_NAME", "articles"))
except Exception:
    MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
    DB_NAME = os.getenv("DB_NAME", "news_big_data")
    COLLECTION_NAME = os.getenv("COLLECTION_NAME", "articles")

_client = None
_is_mock = False


def get_db_client() -> Tuple[MongoClient, bool]:
    """
    Returns a PyMongo MongoClient instance.
    If real MongoDB (Atlas/Local) is unavailable, falls back to in-memory mongomock.
    Returns: (client, is_mock)
    """
    global _client, _is_mock

    if _client is not None:
        return _client, _is_mock

    # Try connecting to standard PyMongo client
    try:
        # Short timeout for connection check (3 seconds)
        client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=3000)
        # Force a call to test server availability
        client.admin.command('ping')
        _client = client
        _is_mock = False
        return _client, False
    except (ConnectionFailure, ServerSelectionTimeoutError, Exception) as e:
        # Fallback to mongomock for seamless offline/demo functionality
        import mongomock
        _client = mongomock.MongoClient()
        _is_mock = True
        return _client, True


def get_db() -> Database:
    """Returns the MongoDB database instance."""
    client, _ = get_db_client()
    return client[DB_NAME]


def get_collection() -> Collection:
    """Returns the articles MongoDB collection instance."""
    db = get_db()
    return db[COLLECTION_NAME]


def check_connection() -> Tuple[bool, bool, str]:
    """
    Checks MongoDB connection status.
    Returns: (is_connected: bool, is_mock: bool, message: str)
    """
    try:
        client, is_mock = get_db_client()
        if is_mock:
            return True, True, "Operating in Local Mock Mode (In-Memory MongoDB)"
        else:
            return True, False, "Connected to MongoDB Atlas / Remote Cluster"
    except Exception as e:
        return False, False, f"MongoDB Connection Error: {str(e)}"
