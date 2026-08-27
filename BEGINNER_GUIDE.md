# Beginner Guide — News Article Big Data Search Engine

Welcome to the **News Article Big Data Search Engine** project! This guide is written specifically for college students and beginners to understand Big Data Analytics (BDA), MongoDB, Python architecture, and how to comfortably explain this project during a faculty presentation or viva.

---

## 1. Core Big Data & MongoDB Concepts

### What is Big Data?
Big Data refers to datasets so large and complex that traditional relational databases (like MySQL or PostgreSQL running on a single server) struggle to store, search, and analyze them efficiently. Big Data is defined by the **5 Vs**:
1. **Volume**: Storing tens of thousands to millions of articles (e.g. 50,000+ documents).
2. **Velocity**: Rapid ingestion of news articles published every minute across the globe.
3. **Variety**: Semi-structured text data containing headlines, content, dates, and categories.
4. **Veracity**: Ensuring clean data schema validation.
5. **Value**: Deriving publisher trends, category share, and keyword popularity over time.

### Why MongoDB?
MongoDB is a **NoSQL Document Database**. Instead of storing data in rigid rows and columns like SQL, MongoDB stores data as flexible **JSON/BSON documents**.

| Feature | Relational DB (SQL) | MongoDB (NoSQL) |
| :--- | :--- | :--- |
| **Data Format** | Tables, Rows, Columns | Collections, JSON Documents |
| **Schema** | Rigid (ALTER TABLE required) | Flexible ($jsonSchema validator) |
| **Search Engine** | Slow `LIKE '%keyword%'` scan | Inverted Text Index ($text operator) |
| **Scalability** | Vertical (bigger RAM/CPU) | Horizontal (Sharding across clusters) |

---

## 2. Key Database Components Explained

### What is a Collection?
A **Collection** in MongoDB is equivalent to a table in SQL. In this project, the collection is named `articles` inside the `news_big_data` database.

### What is an Index?
An **Index** is a special data structure that stores a small portion of the collection's data in an easily traversable form (like the index at the back of a textbook). Without an index, MongoDB must scan every document in the collection (a **Full Collection Scan**) to find matching documents.
- **Single Index (`source`, `category`)**: Speeds up filtering by a single attribute.
- **Compound Index (`category`, `published_at`)**: Speeds up queries that filter by category AND sort by date.
- **Text Index (`title`, `content`)**: Builds an inverted index tokenizing every word to allow sub-millisecond keyword searches.

### What is Full-Text Search?
Unlike simple substring matching (`LIKE '%AI%'`), MongoDB's **Full-Text Search**:
- Ignores stop words (e.g. "and", "the", "is").
- Handles case-insensitivity automatically.
- Assigns a **Relevance Score** (`textScore`) based on how many query terms match and where they appear (words in headlines score higher due to weight=3).

### What is an Aggregation Pipeline?
An **Aggregation Pipeline** is a framework for data transformation in MongoDB. Documents pass through a multi-stage pipeline where each stage transforms the data:
- `$match`: Filters documents (like `WHERE` in SQL).
- `$project`: Reshapes documents or extracts date parts (e.g. `%Y-%m`).
- `$group`: Groups documents by key and calculates totals (like `GROUP BY` in SQL).
- `$sort`: Orders the aggregated results (like `ORDER BY` in SQL).
- `$facet`: Executes multiple aggregation pipelines concurrently on the same input data.

---

## 3. Project File Structure & Architecture

```
news-big-data-search-engine/
├── app.py                      # Streamlit User Interface Dashboard
├── requirements.txt            # Python dependencies
├── .env.example / .env         # Environment configuration
├── README.md                   # Setup guide
│
├── config/
│   └── database.py             # MongoDB connection manager & local fallback
│
├── database/
│   ├── schema.py               # JSON Schema validation rules
│   ├── indexes.py              # Index creation script & academic rationale
│   └── seed_data.py            # 50,000+ article bulk batch generator
│
├── services/
│   ├── search_service.py       # Full-text search engine ($text queries & snippets)
│   ├── analytics_service.py    # MongoDB aggregation pipelines
│   └── report_service.py       # ReportLab PDF report exporter
│
├── utils/
│   └── helpers.py              # Text snippet highlighter, formatting, Plotly theme
│
├── reports/                    # Directory for generated PDF reports
├── data/
│   └── sample_articles.json    # Sample 1,000 articles fallback
│
└── tests/
    └── test_suite.py           # Automated test suite
```

---

## 4. Application Data Flow

1. **Seeding Phase**: `seed_data.py` uses `Faker` to generate 50,000 news articles and inserts them into MongoDB using `insert_many(batch)` in batches of 2,500 for maximum speed.
2. **Indexing Phase**: `indexes.py` builds the `$text` index and compound indexes on MongoDB.
3. **User Search**: The user enters a query in Streamlit (`app.py`), which calls `search_service.py`. PyMongo sends a `$text` query to MongoDB, returning scored results and context snippets.
4. **Analytics Dashboard**: Streamlit calls `analytics_service.py`, executing server-side aggregation pipelines to compute counts by publisher, category, and month, rendering them into Plotly charts.
5. **PDF Export**: Clicking "Generate PDF Report" invokes `report_service.py`, compiling all BDA insights into a PDF file using ReportLab.

---

## 5. Viva Presentation Checklist

When presenting this project to your faculty or evaluator:
1. **Open Streamlit Dashboard**: Run `streamlit run app.py`.
2. **Highlight the KPI Bar**: Point out the **Total Articles** count (~50,000), Active Publishers, Categories, and Timeline Scope.
3. **Demonstrate Full-Text Search**: Click demo chips ("artificial intelligence", "climate change", "cricket") and highlight the relevance score and snippet text.
4. **Explain Aggregation Pipelines**: Show the **Publisher Analysis** and **Category Analysis** charts, explaining that all computations happen inside MongoDB via `$group` aggregation pipelines rather than loading 50,000 documents into Python RAM.
5. **Demonstrate Keyword Trends**: Type "technology" or "elections" into the Keyword Trend tab to show monthly frequency timelines.
6. **Download PDF Report**: Click "Generate PDF Report" and open the PDF file to showcase academic documentation rigor.
