# 25+ Viva Questions & Answers — News Article Big Data Search Engine

This document contains 25 detailed viva questions and concise answers designed to help you excel in your academic Big Data Analytics (BDA) project presentation.

---

### Q1: What is Big Data, and how does this project demonstrate Big Data concepts?
**Answer:** Big Data refers to datasets characterized by High Volume, Velocity, Variety, Veracity, and Value (the 5 Vs). This project demonstrates Big Data by storing and searching 50,000+ news articles (Volume), supporting continuous document ingestion (Velocity), storing semi-structured news data with varied headlines and paragraphs (Variety), enforcing document validation via `$jsonSchema` (Veracity), and deriving publisher/category insights using MongoDB Aggregation Pipelines (Value).

### Q2: Why did you choose MongoDB instead of a Relational Database like MySQL?
**Answer:** Relational databases use rigid tabular schemas and struggle with full-text keyword searches across millions of documents (`LIKE '%query%'` requires slow full table scans). MongoDB is a NoSQL document database that stores articles as native BSON documents, supports dynamic field structures, scales horizontally via sharding, and includes built-in inverted text indexing for sub-second text search.

### Q3: What is the difference between SQL and NoSQL terminology?
**Answer:**
- Database → Database
- Table → Collection
- Row → Document (JSON/BSON)
- Column → Field
- Primary Key (`PRIMARY KEY`) → `_id` or indexed `article_id`
- `GROUP BY` → `$group` Aggregation Stage

### Q4: What is BSON, and why does MongoDB use it instead of plain JSON?
**Answer:** BSON stands for **Binary JSON**. It is a binary-encoded serialization format used by MongoDB to store documents. BSON extends JSON by adding data types like `Date`, `ObjectId`, `32-bit/64-bit Integers`, and `Binary Data`. BSON is faster to parse and index compared to plain text JSON.

### Q5: What is a MongoDB Index, and why is it important for Big Data?
**Answer:** An index is a specialized data structure (typically a B-Tree or Inverted Index) that stores a small, sorted portion of the collection's dataset. Without an index, MongoDB must perform a full collection scan (scanning all 50,000+ documents) to evaluate a query. Indexes reduce query time complexity from $O(N)$ to $O(\log N)$ or $O(1)$.

### Q6: How does Full-Text Search work in MongoDB?
**Answer:** MongoDB full-text search uses an **Inverted Text Index**. It tokenizes text, removes language stop words (e.g. "a", "an", "the"), converts words to stems (e.g. "running" → "run"), and maps words to document IDs. When a user searches for `"artificial intelligence"`, MongoDB quickly looks up the pre-indexed tokens rather than scanning content body paragraphs.

### Q7: What are Index Weights in MongoDB Text Search?
**Answer:** Weights allow prioritizing search relevance across different document fields. In our project, `title` has a weight of **3** and `content` has a weight of **1**. This ensures that an article with the search keyword in its headline ranks higher in relevance score than an article where the keyword only appears in the body.

### Q8: What is `textScore` in MongoDB?
**Answer:** `textScore` is a numerical value computed by MongoDB representing how well a document matches a `$text` search query based on term frequency, field weights, and word proximity. Results can be sorted using `{"score": {"$meta": "textScore"}}`.

### Q9: What is a Compound Index, and which one did you implement?
**Answer:** A compound index is an index constructed on multiple fields. We implemented `[("category", ASCENDING), ("published_at", DESCENDING)]`. This optimizes queries that filter articles by a specific category (e.g., "Technology") and simultaneously sort the results chronologically by publication date.

### Q10: What is a MongoDB Aggregation Pipeline?
**Answer:** An Aggregation Pipeline is a multi-stage framework for data processing and analysis. Documents pass sequentially through stages such as `$match` (filter), `$project` (transformation), `$group` (aggregation), `$sort` (ordering), and `$facet` (multi-pipeline execution). Computations are performed server-side on the database engine.

### Q11: What is the purpose of the `$facet` aggregation stage?
**Answer:** `$facet` allows executing multiple aggregation pipelines concurrently within a single query stage on the same set of input documents. In our project, `$facet` computes total article count, unique publisher count, unique category count, and min/max date bounds in a single database round-trip.

### Q12: How does your application prevent out-of-memory errors in Python when analyzing 50,000 articles?
**Answer:** Instead of loading 50,000 full document payloads into Python memory and processing them with Pandas loops, we push all grouping, counting, and sorting down to the MongoDB database engine using Aggregation Pipelines. Python only receives the small aggregated summary table (e.g. 9 category counts), minimizing RAM usage.

### Q13: How does the data seeder (`seed_data.py`) insert 50,000 articles efficiently?
**Answer:** Inserting 50,000 documents one-by-one requires 50,000 individual network round-trips to the database, which is extremely slow. We use **Bulk Insertion** (`collection.insert_many(batch, ordered=False)`) in batches of 2,500 documents. This reduces network overhead and completes seeding in seconds.

### Q14: What is Schema Validation in MongoDB?
**Answer:** Although MongoDB is schema-flexible, production applications require data consistency. We configured `$jsonSchema` validation on the `articles` collection to enforce required fields (`article_id`, `title`, `content`, `source`, `category`, `published_at`) and restrict categories to an approved enumeration list.

### Q15: How does PyMongo manage database connections?
**Answer:** PyMongo automatically manages a **Connection Pool**. When `MongoClient` is initialized, it maintains open TCP sockets to MongoDB Atlas, reusing existing connections across multiple application requests rather than opening and closing sockets repeatedly.

### Q16: How does the application handle offline mode or missing MongoDB Atlas credentials?
**Answer:** In `config/database.py`, if the MongoDB Atlas URI is missing or unreachable, the system automatically falls back to an in-memory `mongomock` client. This guarantees 100% application stability and allows demonstrating all dashboard features seamlessly during faculty evaluation.

### Q17: What is Streamlit, and why is it useful for Big Data Analytics applications?
**Answer:** Streamlit is a Python web framework designed for rapid development of data science and machine learning applications. It allows building interactive web dashboards directly in Python without writing HTML/CSS/JS boilerplate code, making it ideal for academic BDA demonstrations.

### Q18: What data visualization library did you integrate with Streamlit?
**Answer:** We integrated **Plotly Express**. Plotly generates responsive, interactive JavaScript charts (bar charts, donut charts, area line charts) that support hover tooltips, zooming, and dynamic re-rendering based on Streamlit widget inputs.

### Q19: How is the PDF report generated in `report_service.py`?
**Answer:** We used **ReportLab**, a Python library for PDF generation. The service queries live aggregation metrics from MongoDB, builds flowable elements (Paragraphs, Tables, HRFlowables), applies explicit styling (fonts, table cell backgrounds, colors), and compiles an executive PDF report saved in the `reports/` directory.

### Q20: How are environment variables handled in your application?
**Answer:** Sensitive configuration parameters like the MongoDB Atlas URI (`MONGODB_URI`) are stored in a `.env` file and loaded into Python's environment using `python-dotenv`. `.env` is listed in `.gitignore` to prevent committing secret credentials to public git repositories. Template configuration is provided via `.env.example`.

### Q21: What is Sharding in MongoDB, and how does it relate to scaling this project?
**Answer:** Sharding is MongoDB's method for horizontal scaling across a cluster of machine nodes. Documents are partitioned across shards using a **Shard Key** (e.g. `category` or `article_id`). If our dataset grew from 50,000 to 50,000,000 articles, sharding would distribute read/write traffic and storage across multiple database servers.

### Q22: What is the difference between single-word search and phrase search in MongoDB text search?
**Answer:** Searching `artificial intelligence` (without quotes) matches documents containing "artificial" OR "intelligence". Enclosing the term in escaped double quotes `"\"artificial intelligence\""` performs a exact phrase search matching only documents where both words appear consecutively in that exact order.

### Q23: How does the snippet extraction algorithm in `utils/helpers.py` work?
**Answer:** The helper scans the article content for the first occurrence of any keyword using regular expressions (`re.compile`), extracts a window of ~240 characters surrounding the keyword match, prepends/appends ellipsis (`...`), and wraps matching words in HTML `<mark>` tags for visual term highlighting.

### Q24: What are the primary limitations of the current architecture?
**Answer:**
1. Text indexing does not support real-time semantic vector search (unlike vector embeddings with Cosine Similarity).
2. The current deployment relies on single-node or free-tier Atlas clusters; high availability in production requires a multi-region Replica Set.
3. Automated document ingestion relies on a synthetic generator (`Faker`) rather than a live news API scraper pipeline (e.g. NewsAPI / Kafka stream).

### Q25: How would you enhance this project in the future?
**Answer:**
1. **Real-time News Scraping**: Integrate Apache Kafka / Airflow pipelines with NewsAPI or RSS feeds for real-time article ingestion.
2. **AI / LLM Summarization**: Integrate Gemini / OpenAI models to summarize search results automatically.
3. **Vector / Hybrid Search**: Add MongoDB Atlas Vector Search using embeddings for semantic concept matching beyond exact keywords.
4. **User Authentication**: Add user accounts with saved search alerts and bookmarked news articles.
