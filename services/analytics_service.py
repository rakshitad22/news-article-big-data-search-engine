"""
Big Data Analytics Service for MongoDB News Search Engine.
Implements MongoDB Aggregation Pipelines for large-scale data analysis without memory overload.
"""

from typing import Dict, List, Optional
from config.database import get_collection


def get_overview_kpis() -> Dict:
    """
    Executes a multi-faceted MongoDB aggregation pipeline to extract core KPIs.
    Returns:
        Dict: total_articles, total_publishers, total_categories, min_date, max_date
    """
    collection = get_collection()

    pipeline = [
        {
            "$facet": {
                "total_articles": [
                    {"$count": "count"}
                ],
                "unique_publishers": [
                    {"$group": {"_id": "$source"}},
                    {"$count": "count"}
                ],
                "unique_categories": [
                    {"$group": {"_id": "$category"}},
                    {"$count": "count"}
                ],
                "date_bounds": [
                    {
                        "$group": {
                            "_id": None,
                            "min_date": {"$min": "$published_at"},
                            "max_date": {"$max": "$published_at"}
                        }
                    }
                ]
            }
        }
    ]

    try:
        results = list(collection.aggregate(pipeline))
        if not results:
            return {
                "total_articles": 0,
                "total_publishers": 0,
                "total_categories": 0,
                "min_date": None,
                "max_date": None
            }

        facet = results[0]
        total_arts = facet["total_articles"][0]["count"] if facet["total_articles"] else 0
        total_pubs = facet["unique_publishers"][0]["count"] if facet["unique_publishers"] else 0
        total_cats = facet["unique_categories"][0]["count"] if facet["unique_categories"] else 0

        bounds = facet["date_bounds"][0] if facet["date_bounds"] else {}
        min_date = bounds.get("min_date")
        max_date = bounds.get("max_date")

        return {
            "total_articles": total_arts,
            "total_publishers": total_pubs,
            "total_categories": total_cats,
            "min_date": min_date,
            "max_date": max_date
        }

    except Exception as e:
        print(f"Error in get_overview_kpis: {e}")
        return {
            "total_articles": collection.count_documents({}),
            "total_publishers": 0,
            "total_categories": 0,
            "min_date": None,
            "max_date": None
        }


def get_publisher_analysis() -> List[Dict]:
    """
    MongoDB Aggregation Pipeline: Publisher-wise article volume breakdown.
    Stage 1: $group by source
    Stage 2: $sort by count descending
    """
    collection = get_collection()

    pipeline = [
        {
            "$group": {
                "_id": "$source",
                "article_count": {"$sum": 1}
            }
        },
        {
            "$sort": {"article_count": -1}
        },
        {
            "$project": {
                "_id": 0,
                "publisher": "$_id",
                "article_count": 1
            }
        }
    ]

    return list(collection.aggregate(pipeline))


def get_category_analysis() -> List[Dict]:
    """
    MongoDB Aggregation Pipeline: Category-wise article distribution.
    Stage 1: $group by category
    Stage 2: $sort by article count descending
    """
    collection = get_collection()

    pipeline = [
        {
            "$group": {
                "_id": "$category",
                "article_count": {"$sum": 1}
            }
        },
        {
            "$sort": {"article_count": -1}
        },
        {
            "$project": {
                "_id": 0,
                "category": "$_id",
                "article_count": 1
            }
        }
    ]

    return list(collection.aggregate(pipeline))


def get_monthly_trend_analysis() -> List[Dict]:
    """
    MongoDB Aggregation Pipeline: Monthly time series news article volume.
    Stage 1: $project year-month format string (%Y-%m)
    Stage 2: $group by month
    Stage 3: $sort by month ascending
    """
    collection = get_collection()

    pipeline = [
        {
            "$project": {
                "month": {
                    "$dateToString": {
                        "format": "%Y-%m",
                        "date": "$published_at"
                    }
                }
            }
        },
        {
            "$group": {
                "_id": "$month",
                "article_count": {"$sum": 1}
            }
        },
        {
            "$sort": {"_id": 1}
        },
        {
            "$project": {
                "_id": 0,
                "month": "$_id",
                "article_count": 1
            }
        }
    ]

    return list(collection.aggregate(pipeline))


def get_monthly_publisher_trend() -> List[Dict]:
    """
    MongoDB Aggregation Pipeline: Monthly publisher volume breakdown.
    Stage 1: $project month and source
    Stage 2: $group by month and source
    Stage 3: $sort by month ascending, article count descending
    """
    collection = get_collection()

    pipeline = [
        {
            "$project": {
                "month": {
                    "$dateToString": {
                        "format": "%Y-%m",
                        "date": "$published_at"
                    }
                },
                "source": 1
            }
        },
        {
            "$group": {
                "_id": {
                    "month": "$month",
                    "source": "$source"
                },
                "article_count": {"$sum": 1}
            }
        },
        {
            "$sort": {"_id.month": 1, "article_count": -1}
        },
        {
            "$project": {
                "_id": 0,
                "month": "$_id.month",
                "publisher": "$_id.source",
                "article_count": 1
            }
        }
    ]

    return list(collection.aggregate(pipeline))


def get_keyword_trend_analysis(keyword: str) -> List[Dict]:
    """
    MongoDB Aggregation Pipeline: Keyword frequency timeline.
    Stage 1: $match using text search query or regex matching
    Stage 2: $project date string (%Y-%m)
    Stage 3: $group by month
    Stage 4: $sort chronologically by month
    """
    if not keyword or not keyword.strip():
        return []

    collection = get_collection()
    kw_clean = keyword.strip()

    # Match stage using text search index
    match_stage = {"$match": {"$text": {"$search": kw_clean}}}

    pipeline = [
        match_stage,
        {
            "$project": {
                "month": {
                    "$dateToString": {
                        "format": "%Y-%m",
                        "date": "$published_at"
                    }
                }
            }
        },
        {
            "$group": {
                "_id": "$month",
                "frequency": {"$sum": 1}
            }
        },
        {
            "$sort": {"_id": 1}
        },
        {
            "$project": {
                "_id": 0,
                "month": "$_id",
                "frequency": 1
            }
        }
    ]

    try:
        results = list(collection.aggregate(pipeline))
        # Fallback to regex if text search returned 0 (e.g. partial match)
        if not results:
            regex_pipeline = [
                {"$match": {"$or": [
                    {"title": {"$regex": kw_clean, "$options": "i"}},
                    {"content": {"$regex": kw_clean, "$options": "i"}}
                ]}},
                {
                    "$project": {
                        "month": {
                            "$dateToString": {
                                "format": "%Y-%m",
                                "date": "$published_at"
                            }
                        }
                    }
                },
                {
                    "$group": {
                        "_id": "$month",
                        "frequency": {"$sum": 1}
                    }
                },
                {"$sort": {"_id": 1}},
                {"$project": {"_id": 0, "month": "$_id", "frequency": 1}}
            ]
            results = list(collection.aggregate(regex_pipeline))

        return results

    except Exception as e:
        print(f"Error in get_keyword_trend_analysis: {e}")
        return []


def get_top_publishers(limit: int = 5) -> List[Dict]:
    """Returns top N publishers by article volume."""
    all_publishers = get_publisher_analysis()
    return all_publishers[:limit]


def get_recent_articles(limit: int = 10) -> List[Dict]:
    """Returns latest articles sorted by published_at DESC."""
    collection = get_collection()
    cursor = collection.find({}, {
        "_id": 0,
        "article_id": 1,
        "title": 1,
        "source": 1,
        "category": 1,
        "published_at": 1
    }).sort("published_at", -1).limit(limit)

    return list(cursor)
