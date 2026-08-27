"""
High-Performance Bulk Seeder for MongoDB News Big Data Search Engine.
Generates 50,000+ realistic news articles using Faker and inserts them efficiently in batches.
"""

import sys
import os
import argparse
import random
import uuid
import json
from datetime import datetime, timedelta, timezone
from faker import Faker

# Add parent directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config.database import get_collection, get_db, check_connection
from database.schema import CATEGORIES, PUBLISHERS, apply_schema_validation
from database.indexes import create_all_indexes

fake = Faker()

# Category-Specific Topic Templates for Realistic News Articles
TOPIC_TEMPLATES = {
    "Technology": [
        ("Breakthrough in Artificial Intelligence and Machine Learning Models",
         "artificial intelligence, neural networks, machine learning, deep learning, GPU acceleration, automation, natural language processing, LLM algorithms"),
        ("Cybersecurity Alert: New Vulnerabilities Found in Cloud Infrastructure",
         "cybersecurity, cloud computing, data privacy, encryption, zero-trust security, malware prevention, network defense"),
        ("Quantum Computing Reaches Milestone in Quantum Supremacy Experiments",
         "quantum computing, qubits, supercomputing, semiconductor technology, algorithm acceleration, quantum cryptography"),
        ("Next-Generation Smartphones Feature Neural Processing Units and Solar Charging",
         "smartphones, mobile technology, consumer electronics, 5G networks, battery innovation, silicon chips"),
        ("Autonomous Electric Vehicles Begin Commercial Operations in Major Cities",
         "electric vehicles, autonomous driving, EV batteries, Tesla, self-driving cars, green transportation, smart mobility")
    ],
    "Sports": [
        ("Thrilling Cricket World Cup Final Ends in Dramatic Super Over Victory",
         "cricket, ICC World Cup, stadium, batting century, bowling hat-trick, national team, championship trophy"),
        ("Global Football Tournament Championship Match Sets Worldwide Viewership Record",
         "football, soccer, Champions League, FIFA World Cup, striker goal, penalty shootout, sports arena"),
        ("Olympic Athletes Break Long-Standing World Record in Track and Field",
         "Olympics, athletics, world record, gold medal, marathon runner, sports training, international games"),
        ("Basketball Playoff Thriller Decided by Buzzer-Beater Three-Pointer",
         "basketball, NBA playoffs, three-pointer, championship title, sports broadcast, court strategy"),
        ("Tennis Grand Slam Final Showcases Historic Comeback Victory",
         "tennis, Grand Slam, Wimbledon, match point, serve ace, tournament final, court champions")
    ],
    "Politics": [
        ("Global Leaders Assemble for High-Stakes Summit on International Diplomacy",
         "elections, foreign policy, international summit, diplomatic treaty, political debate, government policy"),
        ("Parliament Passes Landmark Legislation on Economic Reform and Transparency",
         "parliament, legislative bill, voting process, democracy, public policy, government governance"),
        ("Upcoming Presidential Elections Draw Record Voter Turnout in Preliminary Polls",
         "elections, voting booth, political campaigns, candidate debates, ballot results, electoral commission"),
        ("International Treaty Signed to Promote Regional Security and Peacekeeping",
         "peace treaty, United Nations, global security, international relations, diplomatic alliance"),
        ("Supreme Court Delivers Verdict on Civil Rights and Constitutional Law",
         "supreme court, constitutional rights, legal precedent, judicial ruling, justice system")
    ],
    "Entertainment": [
        ("Blockbuster Cinema Release Breaks Worldwide Box Office Records",
         "Hollywood cinema, box office revenue, film festival, red carpet premiere, Oscar award nominees"),
        ("Global Streaming Service Announces Record Subscriber Growth and New Series",
         "streaming platform, television series, binge-watching, entertainment industry, film director"),
        ("International Music Festival Features Legendary Headliners and Rising Stars",
         "music festival, concert tour, album release, Grammy awards, pop culture, live performance"),
        ("Celebrated Author Wins International Literary Prize for Bestselling Novel",
         "literary award, bestselling novel, publishing house, book review, author interview"),
        ("Virtual Reality Gaming Console Launches with Immersive Interactive Experiences",
         "video games, gaming console, virtual reality, esports tournament, digital entertainment")
    ],
    "Business": [
        ("Global Stock Markets Rally Following Federal Reserve Interest Rate Cut",
         "business, stock market, Wall Street, Federal Reserve, interest rates, inflation target, investor confidence"),
        ("Multinational Tech Giant Announces Billion-Dollar Acquisition of AI Startup",
         "corporate acquisition, merger deals, venture capital, startup valuation, business investment, NASDAQ"),
        ("Supply Chain Logistics Modernize with Automated Robotics and Real-Time Tracking",
         "supply chain, global trade, logistics infrastructure, freight shipping, inventory automation"),
        ("Quarterly Earnings Reports Exceed Analyst Predictions Across Banking Sector",
         "corporate earnings, banking sector, revenue growth, profit margin, shareholder dividends"),
        ("Real Estate Market Experiences Demand Surge Driven by Urban Development Projects",
         "real estate, commercial property, urban housing, mortgage rates, construction boom")
    ],
    "Science": [
        ("Deep Space Telescope Captures Unprecedented Images of Distant Galaxies",
         "space exploration, NASA telescope, astrophysics, black holes, exoplanets, astronomy discoveries"),
        ("Climate Change Study Warns of Rapidly Melting Polar Ice Sheets and Rising Sea Levels",
         "climate change, global warming, carbon emissions, environmental conservation, renewable energy, oceanography"),
        ("Gene-Editing Breakthrough Promises Cure for Inherited Genetic Disorders",
         "CRISPR gene editing, molecular biology, genetic research, DNA sequencing, biotechnology breakthrough"),
        ("Renewable Energy Breakthrough: Solar Cells Achieve Record Conversion Efficiency",
         "renewable energy, solar power, clean technology, green grid, photovoltaic research"),
        ("Archeological Excavation Unearths Ancient Lost Civilization Artifacts",
         "archeology, ancient history, historical artifacts, carbon dating, anthropology excavation")
    ],
    "Health": [
        ("New Vaccine Candidate Demonstrates Exceptional Efficacy in Clinical Trials",
         "vaccine research, medical trials, immunology, public health, disease prevention, WHO guidance"),
        ("Neurological Research Uncovers Potential Breakthrough for Alzheimer's Treatment",
         "neurology, brain health, medical research, clinical studies, pharmaceutical development"),
        ("Global Health Summit Emphasizes Mental Health Accessibility and Digital Wellness",
         "mental health, healthcare policy, wellness initiatives, telemedicine, public health awareness"),
        ("Innovative Surgical Robot Performs High-Precision Procedures with Rapid Recovery",
         "robotic surgery, medical technology, hospital innovation, patient care, surgical advancement"),
        ("Nutritional Science Study Highlights Long-Term Cardiovascular Benefits of Mediterranean Diet",
         "nutrition science, preventive medicine, cardiovascular health, wellness lifestyle, dietary research")
    ],
    "World": [
        ("International Disaster Relief Operations Mobilize Following Coastal Cyclone",
         "humanitarian relief, natural disaster, United Nations aid, emergency response, international solidarity"),
        ("Cross-Border Infrastructure Project Connects Energy Grids Across Three Nations",
         "international infrastructure, cross-border trade, energy grid, regional integration, economic development"),
        ("Global Climate Conference Reaches Consensus on Carbon Reduction Targets",
         "climate agreement, COP summit, sustainability goals, global emissions, environmental diplomacy"),
        ("Historic Cultural Heritage Sites Reopen to Tourists Following Restoration",
         "world heritage, UNESCO site, international tourism, cultural conservation, historical landmark"),
        ("Maritime Trade Routes Expand as New Deep-Water Container Port Opens",
         "maritime trade, shipping channel, container port, global commerce, trade route")
    ],
    "Education": [
        ("Universities Adopt AI-Driven Personalization to Transform Higher Education",
         "higher education, e-learning platforms, academic research, university campus, educational technology"),
        ("Global Literacy Initiative Achieves Landmark Milestones in Rural Schools",
         "literacy campaign, primary education, rural development, UNESCO education, student empowerment"),
        ("STEM Education Grants Awarded to Secondary Schools to Spark Scientific Innovation",
         "STEM education, science grants, school curriculum, coding workshops, youth innovation"),
        ("Digital Libraries Expand Access to Millions of Free Academic Journals",
         "digital library, open access research, academic publishing, university scholars, digital resources"),
        ("Vocational Training Programs Surge in Response to Growing Green Energy Jobs",
         "vocational training, skill development, workforce education, green jobs, apprenticeship programs")
    ]
}


def generate_article_batch(count: int, start_date: datetime, end_date: datetime):
    """
    Generates a batch of realistic news article dictionaries.
    """
    articles = []
    delta_seconds = int((end_date - start_date).total_seconds())

    for _ in range(count):
        category = random.choice(CATEGORIES)
        publisher = random.choice(PUBLISHERS)
        headline_template, keywords_str = random.choice(TOPIC_TEMPLATES[category])

        # Randomize title slightly to ensure uniqueness
        prefix = random.choice([
            "BREAKING:", "SPECIAL REPORT:", "ANALYSIS:", "UPDATE:", "GLOBAL INSIGHT:",
            "INDUSTRY NEWS:", "EXCLUSIVE:", "TRENDING:", "LATEST:", ""
        ])
        title_suffix = fake.catch_phrase()
        title = f"{prefix} {headline_template} - {title_suffix}".strip()

        # Generate realistic multi-paragraph content containing key concepts
        body_p1 = fake.paragraph(nb_sentences=5)
        body_p2 = f"Key aspects discussed include {keywords_str}. Industry experts from {publisher} highlighted that {fake.sentence()}."
        body_p3 = fake.paragraph(nb_sentences=6)
        body_p4 = f"In summary, {fake.sentence()} Analysts predict that {fake.sentence()}"

        content = f"{body_p1}\n\n{body_p2}\n\n{body_p3}\n\n{body_p4}"

        # Random publication date distributed over time range
        random_seconds = random.randint(0, max(1, delta_seconds))
        published_at = start_date + timedelta(seconds=random_seconds)

        article = {
            "article_id": str(uuid.uuid4()),
            "title": title,
            "content": content,
            "source": publisher,
            "category": category,
            "published_at": published_at
        }
        articles.append(article)

    return articles


def seed_database(total_count: int = 50000, batch_size: int = 2500):
    """
    Seeds the MongoDB collection with simulated news articles in batches.
    """
    print("=" * 65)
    print(f"MongoDB News Big Data Engine — Bulk Data Seeder")
    print("=" * 65)

    is_conn, is_mock, msg = check_connection()
    print(f"[*] Connection Status: {msg}")

    db = get_db()
    collection = get_collection()

    # Apply Schema Validation
    val_status, val_msg = apply_schema_validation(db)
    print(f"[*] Schema Status: {val_msg}")

    # Set date range (e.g. past 18 months to current date)
    end_date = datetime.now(timezone.utc)
    start_date = end_date - timedelta(days=540)

    print(f"[*] Target Article Count: {total_count:,}")
    print(f"[*] Insertion Batch Size: {batch_size:,}")
    print(f"[*] Publication Date Range: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}\n")

    inserted_count = 0
    sample_articles_for_file = []

    # Iterate through batches
    num_batches = (total_count + batch_size - 1) // batch_size
    for b_idx in range(num_batches):
        current_batch_size = min(batch_size, total_count - inserted_count)
        batch = generate_article_batch(current_batch_size, start_date, end_date)

        # Save first 1,000 articles for local sample JSON artifact
        if len(sample_articles_for_file) < 1000:
            sample_articles_for_file.extend(batch[:1000 - len(sample_articles_for_file)])

        try:
            collection.insert_many(batch, ordered=False)
            inserted_count += len(batch)
            percent = (inserted_count / total_count) * 100
            progress_bar = "#" * int(percent // 5) + "-" * (20 - int(percent // 5))
            sys.stdout.write(f"\rProgress: [{progress_bar}] {percent:5.1f}% ({inserted_count:,}/{total_count:,} articles)")
            sys.stdout.flush()
        except Exception as e:
            print(f"\n[!] Error inserting batch {b_idx + 1}: {e}")

    print("\n\n[OK] Bulk insertion phase completed successfully!")

    # Save sample JSON file
    save_sample_json(sample_articles_for_file)

    # Create Indexes
    print("\n[*] Creating MongoDB indexes for search & analytics...")
    indexes = create_all_indexes(collection)
    print(f"[OK] Created {len(indexes)} MongoDB performance indexes.")

    final_count = collection.count_documents({})
    print("=" * 65)
    print(f"SUCCESS: Seeding completed! Total Articles in MongoDB: {final_count:,}")
    print("=" * 65)


def save_sample_json(sample_articles: list, filepath: str = None):
    """Saves a slice of sample articles to a JSON file for quick local testing."""
    if filepath is None:
        filepath = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "sample_articles.json"))

    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    json_serializable = []
    for art in sample_articles:
        art_copy = dict(art)
        if "_id" in art_copy:
            art_copy["_id"] = str(art_copy["_id"])
        if isinstance(art_copy.get("published_at"), datetime):
            art_copy["published_at"] = art_copy["published_at"].isoformat()
        json_serializable.append(art_copy)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(json_serializable, f, indent=2)

    print(f"[*] Saved sample JSON copy ({len(json_serializable):,} articles) to: {filepath}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Seed MongoDB News Big Data Collection")
    parser.add_argument("--count", type=int, default=50000, help="Number of articles to generate (e.g. 1000, 50000, 100000)")
    parser.add_argument("--batch-size", type=int, default=2500, help="Batch size for bulk insertion")

    args = parser.parse_args()
    seed_database(total_count=args.count, batch_size=args.batch_size)
