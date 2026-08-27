"""
MongoDB Schema Definition & Validator Rules for News Big Data Search Engine.
"""

# Supported Categories
CATEGORIES = [
    "Technology",
    "Sports",
    "Politics",
    "Entertainment",
    "Business",
    "Science",
    "Health",
    "World",
    "Education"
]

# Supported News Publishers / Sources
PUBLISHERS = [
    "BBC News",
    "Reuters",
    "CNN",
    "The Wall Street Journal",
    "Bloomberg",
    "The Guardian",
    "Forbes",
    "Wired",
    "TechCrunch",
    "The Hindu"
]

# MongoDB JSON Schema Validator
ARTICLE_SCHEMA = {
    "$jsonSchema": {
        "bsonType": "object",
        "required": ["article_id", "title", "content", "source", "category", "published_at"],
        "properties": {
            "article_id": {
                "bsonType": "string",
                "description": "Unique article identifier (UUID)"
            },
            "title": {
                "bsonType": "string",
                "description": "Article headline title"
            },
            "content": {
                "bsonType": "string",
                "description": "Full body text of news article"
            },
            "source": {
                "bsonType": "string",
                "description": "News publisher / source name"
            },
            "category": {
                "bsonType": "string",
                "enum": CATEGORIES,
                "description": "News article category"
            },
            "published_at": {
                "bsonType": ["date", "string"],
                "description": "Publication timestamp (ISODate or ISO String)"
            }
        }
    }
}


def apply_schema_validation(db, collection_name="articles"):
    """
    Applies JSON Schema validation rules to the MongoDB collection.
    """
    try:
        if collection_name not in db.list_collection_names():
            db.create_collection(collection_name, validator=ARTICLE_SCHEMA)
        else:
            db.command({
                "collMod": collection_name,
                "validator": ARTICLE_SCHEMA
            })
        return True, "Schema validation applied successfully."
    except Exception as e:
        return False, f"Schema validation warning: {str(e)}"
