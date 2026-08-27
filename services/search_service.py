"""
Full-Text Search Engine Service for MongoDB News Big Data Application.
Implements text queries ($text, $meta textScore), filtering, sorting, and snippet extraction.
"""

from typing import Dict, List, Optional, Tuple
from datetime import datetime
from config.database import get_collection
from utils.helpers import extract_snippet


def search_articles(
    query: str = "",
    category: Optional[str] = None,
    source: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    sort_by: str = "relevance",
    limit: int = 20,
    skip: int = 0
) -> Dict:
    """
    Executes a MongoDB full-text search query with filtering, sorting, and snippet extraction.

    Args:
        query: Full-text search term or phrase.
        category: Filter by specific category.
        source: Filter by specific news publisher/source.
        start_date: Filter articles published on or after start_date.
        end_date: Filter articles published on or before end_date.
        sort_by: 'relevance' (text score), 'date_desc' (newest first), 'date_asc' (oldest first).
        limit: Max number of results to return.
        skip: Pagination offset.

    Returns:
        Dict with keys: 'results', 'total_matches', 'query', 'filters_applied'
    """
    collection = get_collection()
    filter_clause = {}
    projection = {}
    sort_spec = []

    # 1. Full-text search clause
    query_str = query.strip() if query else ""
    is_text_search = bool(query_str)

    if is_text_search:
        filter_clause["$text"] = {"$search": query_str}
        projection = {"score": {"$meta": "textScore"}}

    # 2. Metadata filters (category, source, date range)
    if category and category != "All Categories":
        filter_clause["category"] = category

    if source and source != "All Sources":
        filter_clause["source"] = source

    if start_date or end_date:
        date_filter = {}
        if start_date:
            date_filter["$gte"] = start_date
        if end_date:
            date_filter["$lte"] = end_date
        filter_clause["published_at"] = date_filter

    # 3. Sorting specification
    if sort_by == "relevance" and is_text_search:
        sort_spec = [("score", {"$meta": "textScore"})]
    elif sort_by == "date_asc":
        sort_spec = [("published_at", 1)]
    else:  # default or 'date_desc'
        sort_spec = [("published_at", -1)]

    try:
        # Get total matching count
        total_matches = collection.count_documents(filter_clause)

        # Execute cursor query
        cursor = collection.find(filter_clause, projection if projection else None)

        if sort_spec:
            cursor = cursor.sort(sort_spec)

        cursor = cursor.skip(skip).limit(limit)

        results = []
        for doc in cursor:
            # Convert ObjectId if present
            doc_id = str(doc.get("_id", ""))
            doc["_id"] = doc_id

            # Extract snippet with query term highlighting
            doc["snippet"] = extract_snippet(doc.get("content", ""), query_str)
            if "score" in doc:
                doc["score"] = round(float(doc["score"]), 3)
            else:
                doc["score"] = None

            results.append(doc)

        return {
            "results": results,
            "total_matches": total_matches,
            "query": query_str,
            "filters_applied": {
                "category": category,
                "source": source,
                "start_date": start_date,
                "end_date": end_date,
                "sort_by": sort_by
            }
        }

    except Exception as e:
        print(f"Error in search_articles: {e}")
        return {
            "results": [],
            "total_matches": 0,
            "query": query_str,
            "error": str(e),
            "filters_applied": {}
        }


def get_predefined_queries() -> List[str]:
    """Returns list of demonstration queries for faculty / project presentation."""
    from utils.helpers import PREDEFINED_SEARCHES
    return PREDEFINED_SEARCHES
