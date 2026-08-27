"""
Automated Test Suite for News Article Big Data Search Engine.
Tests database connections, schema validation, data seeder, indexing, full-text search,
aggregation pipelines, and PDF report generation.
"""

import sys
import os
import unittest
from datetime import datetime

# Add root project directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config.database import check_connection, get_collection, get_db
from database.schema import CATEGORIES, PUBLISHERS, ARTICLE_SCHEMA
from database.indexes import create_all_indexes, get_index_explanations
from database.seed_data import seed_database
from services.search_service import search_articles, get_predefined_queries
from services.analytics_service import (
    get_overview_kpis, get_publisher_analysis, get_category_analysis,
    get_monthly_trend_analysis, get_keyword_trend_analysis, get_top_publishers
)
from services.report_service import generate_pdf_report
from utils.helpers import extract_snippet, format_number, format_datetime


class TestNewsBigDataEngine(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Seeds a small test dataset (1,000 articles) for fast automated testing."""
        print("\n" + "=" * 60)
        print("Running Automated Test Suite for News Big Data Engine")
        print("=" * 60)
        seed_database(total_count=1000, batch_size=500)

    def test_01_database_connection(self):
        """Test MongoDB connection checking helper."""
        is_conn, is_mock, msg = check_connection()
        self.assertTrue(is_conn, "Database connection should be True.")
        self.assertIsInstance(msg, str)
        print(f"[OK] Connection Check Passed: {msg}")

    def test_02_schema_and_categories(self):
        """Test schema categories and required properties."""
        self.assertIn("Technology", CATEGORIES)
        self.assertIn("BBC News", PUBLISHERS)
        self.assertIn("required", ARTICLE_SCHEMA["$jsonSchema"])
        print("[OK] Schema and Category Validation Passed.")

    def test_03_index_creation(self):
        """Test MongoDB index creation script."""
        collection = get_collection()
        created_indexes = create_all_indexes(collection)
        self.assertGreater(len(created_indexes), 0, "Indexes should be created.")

        explanations = get_index_explanations()
        self.assertIn("text_search_index", explanations)
        print("[OK] Index Creation & Explanation Retrieval Passed.")

    def test_04_full_text_search(self):
        """Test full-text search query execution and snippet extraction."""
        res = search_articles(query="artificial intelligence", limit=5)
        self.assertIn("results", res)
        self.assertIn("total_matches", res)

        if res["results"]:
            first_art = res["results"][0]
            self.assertIn("snippet", first_art)
            self.assertIn("title", first_art)

        print(f"[OK] Full-Text Search Query Passed ({res['total_matches']} matches found).")

    def test_05_search_with_category_and_source_filters(self):
        """Test search with category and source filters."""
        res = search_articles(
            query="technology",
            category="Technology",
            source="TechCrunch",
            limit=5
        )
        self.assertIn("results", res)
        for art in res["results"]:
            self.assertEqual(art["category"], "Technology")
            self.assertEqual(art["source"], "TechCrunch")
        print("[OK] Filtered Search Passed.")

    def test_06_analytics_aggregation_kpis(self):
        """Test BDA KPI overview aggregation pipeline."""
        kpis = get_overview_kpis()
        self.assertGreater(kpis["total_articles"], 0)
        self.assertGreater(kpis["total_publishers"], 0)
        self.assertGreater(kpis["total_categories"], 0)
        print(f"[OK] Analytics KPI Overview Passed (Total: {kpis['total_articles']} articles).")

    def test_07_analytics_publisher_and_category(self):
        """Test publisher and category aggregation pipelines."""
        pubs = get_publisher_analysis()
        cats = get_category_analysis()

        self.assertIsInstance(pubs, list)
        self.assertIsInstance(cats, list)
        self.assertGreater(len(pubs), 0)
        self.assertGreater(len(cats), 0)
        print(f"[OK] Publisher & Category Aggregations Passed ({len(pubs)} publishers, {len(cats)} categories).")

    def test_08_monthly_time_trend(self):
        """Test monthly time series aggregation pipeline."""
        trends = get_monthly_trend_analysis()
        self.assertIsInstance(trends, list)
        self.assertGreater(len(trends), 0)
        print(f"[OK] Monthly Volume Aggregation Passed ({len(trends)} months covered).")

    def test_09_keyword_trend_analysis(self):
        """Test keyword frequency timeline pipeline."""
        kw_trends = get_keyword_trend_analysis("technology")
        self.assertIsInstance(kw_trends, list)
        print(f"[OK] Keyword Trend Tracker Passed ({len(kw_trends)} timeline points).")

    def test_10_pdf_report_generation(self):
        """Test ReportLab PDF generation service."""
        filepath = generate_pdf_report(output_dir="reports")
        self.assertTrue(os.path.exists(filepath), "PDF report file should exist.")
        self.assertGreater(os.path.getsize(filepath), 1000, "PDF file size should be > 1KB.")
        print(f"[OK] PDF Report Generation Passed ({os.path.basename(filepath)} created).")


if __name__ == "__main__":
    unittest.main()
