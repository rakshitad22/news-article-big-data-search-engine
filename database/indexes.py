"""
MongoDB Indexing Strategy for News Big Data Search Engine.
Provides index creation functions and detailed academic explanations for each index.
"""

import sys
import os
from pymongo import TEXT, ASCENDING, DESCENDING
from pymongo.errors import PyMongoError

# Add parent directory to path when executing script directly
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config.database import get_collection


INDEX_EXPLANATIONS = {
    "text_search_index": {
        "fields": "title (weight: 3), content (weight: 1)",
        "type": "Full-Text Index",
        "purpose": "Enables high-performance keyword search using MongoDB $text operator.",
        "why_useful": "Text indexing tokenizes text, removes stop words, and enables stem matching. Assigning a weight of 3 to 'title' ensures matching words in headlines score higher relevance."
    },
    "unique_article_id": {
        "fields": "article_id (ASCENDING, Unique)",
        "type": "Unique B-Tree Index",
        "purpose": "Primary key index for unique article reference lookups.",
        "why_useful": "Guarantees zero duplicate articles and speeds up direct document lookup by article ID from O(N) full-collection scan to O(log N)."
    },
    "source_index": {
        "fields": "source (ASCENDING)",
        "type": "Single Field Index",
        "purpose": "Accelerates publisher filtering and publisher aggregation pipelines ($group by source).",
        "why_useful": "Eliminates full collection scans when computing publisher market share or filtering search results by news source."
    },
    "category_index": {
        "fields": "category (ASCENDING)",
        "type": "Single Field Index",
        "purpose": "Accelerates category filtering and category aggregations ($group by category).",
        "why_useful": "Allows instant filtering across categories (Technology, Sports, Politics) in large datasets."
    },
    "published_at_index": {
        "fields": "published_at (DESCENDING)",
        "type": "Single Field Index",
        "purpose": "Accelerates chronological sorting and time-trend volume analysis.",
        "why_useful": "Allows instant fetching of the newest news articles and speeds up monthly time series aggregation pipelines."
    },
    "compound_category_date": {
        "fields": "category (ASCENDING), published_at (DESCENDING)",
        "type": "Compound Index",
        "purpose": "Optimizes queries combining category filtering with date sorting.",
        "why_useful": "Supports multi-field queries (e.g. 'Latest Technology news') without requiring in-memory sorting."
    }
}


def create_all_indexes(collection=None):
    """
    Creates all required indexes on the news articles collection.
    Returns: List of created index names.
    """
    if collection is None:
        collection = get_collection()

    created_indexes = []

    try:
        # 1. Full-Text Search Index over title and content
        text_idx = collection.create_index(
            [("title", TEXT), ("content", TEXT)],
            weights={"title": 3, "content": 1},
            name="text_search_index",
            background=True
        )
        created_indexes.append(text_idx)

        # 2. Unique Article ID Index
        id_idx = collection.create_index(
            [("article_id", ASCENDING)],
            unique=True,
            name="unique_article_id",
            background=True
        )
        created_indexes.append(id_idx)

        # 3. Source / Publisher Index
        source_idx = collection.create_index(
            [("source", ASCENDING)],
            name="source_index",
            background=True
        )
        created_indexes.append(source_idx)

        # 4. Category Index
        cat_idx = collection.create_index(
            [("category", ASCENDING)],
            name="category_index",
            background=True
        )
        created_indexes.append(cat_idx)

        # 5. Publication Date Index
        date_idx = collection.create_index(
            [("published_at", DESCENDING)],
            name="published_at_index",
            background=True
        )
        created_indexes.append(date_idx)

        # 6. Compound Index (Category + Published Date)
        compound_idx = collection.create_index(
            [("category", ASCENDING), ("published_at", DESCENDING)],
            name="compound_category_date",
            background=True
        )
        created_indexes.append(compound_idx)

        return created_indexes

    except PyMongoError as e:
        print(f"Error creating indexes: {e}")
        return created_indexes


def get_index_explanations():
    """Returns academic dictionary explaining the index design strategy."""
    return INDEX_EXPLANATIONS


if __name__ == "__main__":
    print("=" * 60)
    print("MongoDB News Search Engine — Creating Indexes")
    print("=" * 60)
    indexes = create_all_indexes()
    print(f"Successfully created {len(indexes)} indexes:")
    for idx_name in indexes:
        print(f"  - {idx_name}")
    print("\nIndexing strategy completed successfully.")
