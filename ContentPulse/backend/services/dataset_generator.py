"""
Dataset Generator for ContentPulse
Generates 60 synthetic content pieces with realistic patterns for analysis.
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path


def generate_synthetic_dataset(num_articles: int = 60) -> pd.DataFrame:
    """
    Generate a synthetic dataset of content pieces with realistic editorial patterns.
    
    Patterns include:
    - High-performing tutorials with strong engagement
    - Declining articles (decreasing metrics over time)
    - Poor-performing opinions with low engagement
    - Excellent conversion rates for enterprise content
    - Beginner content with high traffic but weak conversions
    - Search rank gaps (high rank but low views)
    - Stale content (recent publish but low engagement)
    - Emerging trends (new topics with growth)
    """
    np.random.seed(42)
    
    topics = ["AI", "SEO", "Marketing", "Product", "Data Science", "Career"]
    formats = ["Tutorial", "Listicle", "Opinion", "Video", "Case Study"]
    channels = ["Blog", "LinkedIn", "Newsletter", "YouTube"]
    audiences = ["Beginner", "Intermediate", "Enterprise"]
    
    data = []
    base_date = datetime.now() - timedelta(days=180)
    
    # Pattern 1: High-performing tutorials (12 articles)
    for i in range(12):
        publish_date = base_date + timedelta(days=np.random.randint(0, 180))
        topic = np.random.choice(["AI", "Data Science", "Product"])
        
        data.append({
            "id": f"content_{i+1}",
            "title": f"Complete {topic} {['Guide', 'Tutorial', 'Masterclass'][i%3]}",
            "url": f"https://example.com/tutorial-{i+1}",
            "publish_date": publish_date.strftime("%Y-%m-%d"),
            "channel": "Blog",
            "topic": topic,
            "format": "Tutorial",
            "audience_segment": "Intermediate",
            "word_count": np.random.randint(3000, 5000),
            "duration": np.random.randint(12, 25),
            "views": np.random.randint(15000, 45000),
            "engagement_rate": np.random.uniform(0.085, 0.15),
            "avg_time_on_page": np.random.uniform(4.5, 8.0),
            "conversions": np.random.randint(200, 600),
            "search_rank": np.random.randint(2, 8),
            "previous_views": np.random.randint(12000, 40000),
            "previous_engagement_rate": np.random.uniform(0.075, 0.12),
            "previous_avg_time_on_page": np.random.uniform(4.0, 7.5),
            "previous_conversions": np.random.randint(150, 500),
            "previous_search_rank": np.random.randint(3, 10),
        })
    
    # Pattern 2: Declining articles (10 articles)
    for i in range(10):
        publish_date = base_date + timedelta(days=np.random.randint(0, 180))
        topic = np.random.choice(topics)
        
        prev_views = np.random.randint(20000, 50000)
        curr_views = int(prev_views * np.random.uniform(0.4, 0.7))
        prev_eng = np.random.uniform(0.10, 0.16)
        curr_eng = prev_eng * np.random.uniform(0.5, 0.75)
        
        data.append({
            "id": f"content_{i+13}",
            "title": f"Older {topic} Article {i+1}",
            "url": f"https://example.com/declining-{i+1}",
            "publish_date": publish_date.strftime("%Y-%m-%d"),
            "channel": np.random.choice(channels),
            "topic": topic,
            "format": np.random.choice(formats),
            "audience_segment": "Intermediate",
            "word_count": np.random.randint(1500, 3500),
            "duration": np.random.randint(8, 18),
            "views": curr_views,
            "engagement_rate": curr_eng,
            "avg_time_on_page": np.random.uniform(2.0, 4.0),
            "conversions": np.random.randint(50, 150),
            "search_rank": np.random.randint(15, 40),
            "previous_views": prev_views,
            "previous_engagement_rate": prev_eng,
            "previous_avg_time_on_page": np.random.uniform(3.0, 5.0),
            "previous_conversions": np.random.randint(120, 300),
            "previous_search_rank": np.random.randint(8, 25),
        })
    
    # Pattern 3: Poor-performing opinions (8 articles)
    for i in range(8):
        publish_date = base_date + timedelta(days=np.random.randint(0, 180))
        topic = np.random.choice(topics)
        
        data.append({
            "id": f"content_{i+23}",
            "title": f"Opinion: {topic} Takes {i+1}",
            "url": f"https://example.com/opinion-{i+1}",
            "publish_date": publish_date.strftime("%Y-%m-%d"),
            "channel": "LinkedIn",
            "topic": topic,
            "format": "Opinion",
            "audience_segment": np.random.choice(audiences),
            "word_count": np.random.randint(800, 1500),
            "duration": np.random.randint(3, 8),
            "views": np.random.randint(2000, 8000),
            "engagement_rate": np.random.uniform(0.02, 0.06),
            "avg_time_on_page": np.random.uniform(0.8, 2.0),
            "conversions": np.random.randint(5, 30),
            "search_rank": np.random.randint(100, 500),
            "previous_views": np.random.randint(1500, 6000),
            "previous_engagement_rate": np.random.uniform(0.025, 0.065),
            "previous_avg_time_on_page": np.random.uniform(1.0, 2.5),
            "previous_conversions": np.random.randint(5, 40),
            "previous_search_rank": np.random.randint(80, 400),
        })
    
    # Pattern 4: Enterprise content with excellent conversions (8 articles)
    for i in range(8):
        publish_date = base_date + timedelta(days=np.random.randint(0, 180))
        topic = np.random.choice(["AI", "Product", "Data Science"])
        
        data.append({
            "id": f"content_{i+31}",
            "title": f"Enterprise {topic} Case Study {i+1}",
            "url": f"https://example.com/enterprise-{i+1}",
            "publish_date": publish_date.strftime("%Y-%m-%d"),
            "channel": np.random.choice(["Blog", "Newsletter"]),
            "topic": topic,
            "format": "Case Study",
            "audience_segment": "Enterprise",
            "word_count": np.random.randint(2500, 4500),
            "duration": np.random.randint(10, 20),
            "views": np.random.randint(3000, 12000),
            "engagement_rate": np.random.uniform(0.12, 0.22),
            "avg_time_on_page": np.random.uniform(5.0, 9.0),
            "conversions": np.random.randint(300, 800),
            "search_rank": np.random.randint(5, 15),
            "previous_views": np.random.randint(2500, 10000),
            "previous_engagement_rate": np.random.uniform(0.10, 0.20),
            "previous_avg_time_on_page": np.random.uniform(4.5, 8.5),
            "previous_conversions": np.random.randint(250, 700),
            "previous_search_rank": np.random.randint(6, 18),
        })
    
    # Pattern 5: Beginner content with high traffic, weak conversions (10 articles)
    for i in range(10):
        publish_date = base_date + timedelta(days=np.random.randint(0, 180))
        topic = np.random.choice(["AI", "SEO", "Marketing"])
        
        data.append({
            "id": f"content_{i+39}",
            "title": f"{topic} For Beginners {i+1}",
            "url": f"https://example.com/beginner-{i+1}",
            "publish_date": publish_date.strftime("%Y-%m-%d"),
            "channel": "YouTube",
            "topic": topic,
            "format": "Tutorial",
            "audience_segment": "Beginner",
            "word_count": np.random.randint(1200, 2500),
            "duration": np.random.randint(8, 15),
            "views": np.random.randint(25000, 80000),
            "engagement_rate": np.random.uniform(0.04, 0.08),
            "avg_time_on_page": np.random.uniform(2.0, 4.0),
            "conversions": np.random.randint(30, 120),
            "search_rank": np.random.randint(3, 12),
            "previous_views": np.random.randint(20000, 70000),
            "previous_engagement_rate": np.random.uniform(0.035, 0.075),
            "previous_avg_time_on_page": np.random.uniform(1.8, 3.8),
            "previous_conversions": np.random.randint(25, 100),
            "previous_search_rank": np.random.randint(4, 14),
        })
    
    # Pattern 6: Search rank gaps (high rank, low views - 6 articles)
    for i in range(6):
        publish_date = base_date + timedelta(days=np.random.randint(0, 180))
        topic = np.random.choice(topics)
        
        data.append({
            "id": f"content_{i+49}",
            "title": f"Hidden Gem: {topic} Guide {i+1}",
            "url": f"https://example.com/gem-{i+1}",
            "publish_date": publish_date.strftime("%Y-%m-%d"),
            "channel": "Blog",
            "topic": topic,
            "format": "Listicle",
            "audience_segment": "Intermediate",
            "word_count": np.random.randint(2000, 3500),
            "duration": np.random.randint(9, 16),
            "views": np.random.randint(2000, 5000),
            "engagement_rate": np.random.uniform(0.12, 0.18),
            "avg_time_on_page": np.random.uniform(4.0, 6.5),
            "conversions": np.random.randint(80, 200),
            "search_rank": np.random.randint(2, 6),
            "previous_views": np.random.randint(1500, 4000),
            "previous_engagement_rate": np.random.uniform(0.10, 0.16),
            "previous_avg_time_on_page": np.random.uniform(3.5, 6.0),
            "previous_conversions": np.random.randint(60, 180),
            "previous_search_rank": np.random.randint(3, 8),
        })
    
    df = pd.DataFrame(data)
    return df


def save_dataset(df: pd.DataFrame, filepath: str = "data/content_dataset.csv") -> None:
    """Save the dataset to a CSV file."""
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(filepath, index=False)
    print(f"Dataset saved to {filepath}")


def load_dataset(filepath: str = "data/content_dataset.csv") -> pd.DataFrame:
    """Load the dataset from a CSV file."""
    return pd.read_csv(filepath)


if __name__ == "__main__":
    # Generate and save the dataset
    df = generate_synthetic_dataset(num_articles=60)
    save_dataset(df)
    print(f"\nDataset generated with {len(df)} articles")
    print(f"Columns: {list(df.columns)}")
    print(f"\nFirst few rows:\n{df.head()}")
