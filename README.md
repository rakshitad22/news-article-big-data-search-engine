# News Article Big Data Search Engine

An academic-grade, enterprise-ready **Big Data Analytics (BDA)** application built with **MongoDB**, **PyMongo**, **Streamlit**, **Pandas**, **Plotly**, **ReportLab**, and **Faker**. 

The system stores, indexes, searches, analyzes, and reports on **50,000+ news articles** efficiently using MongoDB Atlas full-text indexes and server-side aggregation pipelines.

---

## 🌟 Key Features

1. **Large-Scale News Storage**: High-performance MongoDB storage capable of handling 50,000 to 100,000+ news articles.
2. **MongoDB Full-Text Search**: Inverted `$text` search index supporting relevance scoring (`textScore`), keyword stem matching, and term weighting (`title: 3`, `content: 1`).
3. **Contextual Term Highlighting**: Dynamic snippet extractor that highlights matching keywords in search results.
4. **Publisher Analysis**: Server-side aggregation pipeline computing publisher volume distribution and monthly publishing trends.
5. **Category Analysis**: Category breakdown donut and bar charts across 9 major news categories.
6. **Monthly Volume Time Series**: Chronological article production trend lines.
7. **Keyword Trend Tracker**: Timeline frequency tracking for any keyword across publication months.
8. **Automated PDF Report Exporter**: Downloadable academic report generated via ReportLab.
9. **Zero-Dependency Local Fallback**: Operates seamlessly out-of-the-box using in-memory fallback if MongoDB Atlas URI is unconfigured or offline.

---

## 📁 Application Structure

```
news-big-data-search-engine/
│
├── app.py                      # Main Streamlit Dashboard Application
├── requirements.txt            # Python Dependencies
├── .env.example                # Template for Environment Configuration
├── .env                        # Local Environment Variable Configuration
├── .gitignore                  # Git Ignore Rules
├── README.md                   # Complete Setup & Academic Project Guide
├── BEGINNER_GUIDE.md           # Beginner Architecture & NoSQL Concepts Guide
├── VIVA_QUESTIONS.md           # 25+ Viva Questions with Concise Answers
│
├── config/
│   └── database.py             # MongoDB Atlas Connection & Fallback Manager
│
├── database/
│   ├── schema.py               # Document JSON Schema Validator
│   ├── indexes.py              # Index Creation Script & Academic Rationale
│   └── seed_data.py            # High-Performance 50,000+ Article Bulk Seeder
│
├── services/
│   ├── search_service.py       # Full-Text Search Engine ($text queries & snippets)
│   ├── analytics_service.py    # BDA MongoDB Aggregation Pipelines
│   └── report_service.py       # ReportLab PDF Report Generator
│
├── utils/
│   └── helpers.py              # Text Snippet Highlighter, Formatting, Plotly Theme
│
├── reports/                    # Directory for Generated PDF Reports
├── data/
│   └── sample_articles.json    # Sample 1,000 Articles Fallback Copy
│
└── tests/
    └── test_suite.py           # Automated Test Suite for All Components
```

---

## 🛠️ Technology Stack

- **Language**: Python 3.11+
- **Database Engine**: MongoDB Atlas / MongoDB Local (PyMongo driver)
- **Dashboard Framework**: Streamlit
- **Data Analytics & Visualization**: Pandas, Plotly Express
- **PDF Generation**: ReportLab
- **Data Generation**: Faker
- **Environment Management**: python-dotenv
- **Offline Fallback**: mongomock

---

## 🚀 Quick Setup & Installation Guide

### Step 1: Clone or Navigate to Directory
```powershell
cd "c:\Users\DELL\OneDrive\Desktop\bda project"
```

### Step 2: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 3: Configure Environment Variables
Copy `.env.example` to `.env`:
```powershell
cp .env.example .env
```
Edit `.env` to supply your MongoDB Atlas connection string (or use the default local connection string):
```env
MONGODB_URI=mongodb+srv://<username>:<password>@cluster0.mongodb.net/?retryWrites=true&w=majority
DB_NAME=news_big_data
COLLECTION_NAME=articles
```
*(Note: If no Atlas cluster is connected, the app automatically operates in Local Mock Mode without crashing!)*

---

## 🎲 Generating 50,000+ News Articles

Run the bulk data generation script:
```powershell
python database/seed_data.py --count 50000
```
To generate larger datasets (e.g. 100,000 articles):
```powershell
python database/seed_data.py --count 100000
```

---

## ⚡ Creating MongoDB Performance Indexes

To manually trigger index creation:
```powershell
python database/indexes.py
```

Indexes Created:
1. `text_search_index`: `title` (weight: 3), `content` (weight: 1)
2. `unique_article_id`: `article_id` (Unique ASCENDING)
3. `source_index`: `source` (ASCENDING)
4. `category_index`: `category` (ASCENDING)
5. `published_at_index`: `published_at` (DESCENDING)
6. `compound_category_date`: `(category, published_at)`

---

## 🖥️ Launching the Streamlit Application

Run the application dashboard:
```powershell
streamlit run app.py
```
Open your web browser at: `http://localhost:8501`

---

## 🧪 Running the Automated Test Suite

Run the automated PyTest test suite to verify connection, seeding, indexing, search, aggregation pipelines, and PDF report generation:
```powershell
python tests/test_suite.py
```

---

## 📸 Screenshots Checklist for Faculty Demo

Be sure to take screenshots of the following sections for your project documentation:
1. **Overview Dashboard**: Showing total article metrics (~50,000), publisher share bar chart, and category donut chart.
2. **Full-Text Search Engine**: Results for demo queries like `"artificial intelligence"` with score tags and text snippet highlighting.
3. **Publisher Volume Analysis**: Monthly publisher trend line chart.
4. **Category Distribution**: Horizontal category volume bar chart.
5. **Monthly Time Volume Line Chart**: Spline area chart of publication volume.
6. **Keyword Trend Tracker**: Timeline frequency chart for terms like `"elections"` or `"climate"`.
7. **MongoDB Indexing Strategy**: Detailed index explanations expanders.
8. **Generated PDF Report**: Downloaded PDF report opened in a PDF viewer.

---

## 📌 Project Limitations & Future Scope

### Limitations
- Text indexing performs keyword/stem matching rather than semantic neural vector search.
- Synthetic articles are generated via `Faker` templates rather than real-time news API web scrapers.

### Future Enhancements
- Integrate **MongoDB Atlas Vector Search** for semantic AI embeddings.
- Add live news feed scrapers using Apache Kafka / Airflow pipelines.
- Add user accounts with saved news alerts and bookmarks.
