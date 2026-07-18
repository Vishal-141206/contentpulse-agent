"""
Analysis Engine for ContentPulse
Deterministic analytics engine that processes content data and identifies patterns.
No Claude integration here - pure data analytics.
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional
from pathlib import Path
from datetime import datetime
from backend.utils.helpers import configure_logger, handle_service_errors


logger = configure_logger(__name__)


class AnalysisEngine:
    """Deterministic analytics engine for content analysis."""

    def __init__(self, dataset_path: str = "data/content_dataset.csv"):
        """Initialize the analysis engine with a dataset."""
        try:
            logger.debug(f"Loading dataset from {dataset_path}")
            if not Path(dataset_path).exists():
                raise FileNotFoundError(f"Dataset not found at {dataset_path}")
            self.df = pd.read_csv(dataset_path)
            if self.df.empty:
                raise ValueError("Dataset is empty")
            self.ensure_numeric_types()
            logger.info(f"✓ Analysis engine initialized with {len(self.df)} articles")
        except FileNotFoundError as e:
            logger.error(f"Dataset file not found: {str(e)}")
            raise
        except ValueError as e:
            logger.error(f"Invalid dataset: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Failed to initialize analysis engine: {str(e)}")
            raise
    
    def ensure_numeric_types(self) -> None:
        """Convert columns to proper numeric types."""
        numeric_cols = [
            'views', 'engagement_rate', 'avg_time_on_page', 'conversions',
            'search_rank', 'word_count', 'duration',
            'previous_views', 'previous_engagement_rate', 'previous_avg_time_on_page',
            'previous_conversions', 'previous_search_rank'
        ]
        for col in numeric_cols:
            if col in self.df.columns:
                self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
    
    def load_dataset(self, filepath: str) -> pd.DataFrame:
        """Load dataset from file."""
        try:
            logger.debug(f"Loading dataset from {filepath}")
            if not Path(filepath).exists():
                raise FileNotFoundError(f"Dataset not found at {filepath}")
            self.df = pd.read_csv(filepath)
            if self.df.empty:
                raise ValueError("Dataset is empty")
            self.ensure_numeric_types()
            logger.info(f"✓ Dataset loaded: {len(self.df)} articles")
            return self.df
        except FileNotFoundError as e:
            logger.error(f"Dataset file not found: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Failed to load dataset: {str(e)}")
            raise
    
    def segment_by_topic(self) -> Dict[str, pd.DataFrame]:
        """Segment data by topic."""
        return {topic: group for topic, group in self.df.groupby('topic')}
    
    def segment_by_format(self) -> Dict[str, pd.DataFrame]:
        """Segment data by content format."""
        return {fmt: group for fmt, group in self.df.groupby('format')}
    
    def segment_by_audience(self) -> Dict[str, pd.DataFrame]:
        """Segment data by audience segment."""
        return {aud: group for aud, group in self.df.groupby('audience_segment')}
    
    def segment_by_channel(self) -> Dict[str, pd.DataFrame]:
        """Segment data by channel."""
        return {ch: group for ch, group in self.df.groupby('channel')}
    
    def segment_by_length(self) -> Dict[str, pd.DataFrame]:
        """Segment data by content length (short, medium, long)."""
        def categorize_length(words):
            if pd.isna(words):
                return 'Unknown'
            if words < 1500:
                return 'Short'
            elif words < 3000:
                return 'Medium'
            else:
                return 'Long'
        
        self.df['length_category'] = self.df['word_count'].apply(categorize_length)
        return {cat: group for cat, group in self.df.groupby('length_category')}
    
    def compute_statistics(self, data: pd.DataFrame) -> Dict[str, Any]:
        """Compute comprehensive statistics for a dataset."""
        stats = {}
        
        metrics = ['views', 'engagement_rate', 'avg_time_on_page', 'conversions', 'search_rank']
        
        for metric in metrics:
            if metric in data.columns:
                values = data[metric].dropna()
                if len(values) > 0:
                    stats[metric] = {
                        'count': len(values),
                        'mean': float(values.mean()),
                        'median': float(values.median()),
                        'std': float(values.std()),
                        'min': float(values.min()),
                        'max': float(values.max()),
                        'p25': float(values.quantile(0.25)),
                        'p75': float(values.quantile(0.75)),
                    }
        
        return stats
    
    def detect_top_performers(self, n: int = 5) -> List[Dict[str, Any]]:
        """Detect top 5 performers by engagement score."""
        # Engagement score: normalize and combine metrics
        df_copy = self.df.copy()
        
        # Normalize metrics
        df_copy['norm_engagement'] = (df_copy['engagement_rate'] - df_copy['engagement_rate'].min()) / \
                                      (df_copy['engagement_rate'].max() - df_copy['engagement_rate'].min())
        df_copy['norm_views'] = (df_copy['views'] - df_copy['views'].min()) / \
                                (df_copy['views'].max() - df_copy['views'].min())
        df_copy['norm_conversions'] = (df_copy['conversions'] - df_copy['conversions'].min()) / \
                                      (df_copy['conversions'].max() - df_copy['conversions'].min())
        
        # Combined score: 50% engagement, 30% views, 20% conversions
        df_copy['performance_score'] = (
            df_copy['norm_engagement'] * 0.5 +
            df_copy['norm_views'] * 0.3 +
            df_copy['norm_conversions'] * 0.2
        )
        
        top = df_copy.nlargest(n, 'performance_score')
        
        return [
            {
                'id': row['id'],
                'title': row['title'],
                'topic': row['topic'],
                'format': row['format'],
                'views': int(row['views']),
                'engagement_rate': float(row['engagement_rate']),
                'conversions': int(row['conversions']),
                'performance_score': float(row['performance_score']),
            }
            for _, row in top.iterrows()
        ]
    
    def detect_bottom_performers(self, n: int = 5) -> List[Dict[str, Any]]:
        """Detect bottom 5 performers by engagement score."""
        df_copy = self.df.copy()
        
        df_copy['norm_engagement'] = (df_copy['engagement_rate'] - df_copy['engagement_rate'].min()) / \
                                      (df_copy['engagement_rate'].max() - df_copy['engagement_rate'].min())
        df_copy['norm_views'] = (df_copy['views'] - df_copy['views'].min()) / \
                                (df_copy['views'].max() - df_copy['views'].min())
        df_copy['norm_conversions'] = (df_copy['conversions'] - df_copy['conversions'].min()) / \
                                      (df_copy['conversions'].max() - df_copy['conversions'].min())
        
        df_copy['performance_score'] = (
            df_copy['norm_engagement'] * 0.5 +
            df_copy['norm_views'] * 0.3 +
            df_copy['norm_conversions'] * 0.2
        )
        
        bottom = df_copy.nsmallest(n, 'performance_score')
        
        return [
            {
                'id': row['id'],
                'title': row['title'],
                'topic': row['topic'],
                'format': row['format'],
                'views': int(row['views']),
                'engagement_rate': float(row['engagement_rate']),
                'conversions': int(row['conversions']),
                'performance_score': float(row['performance_score']),
            }
            for _, row in bottom.iterrows()
        ]
    
    def detect_hidden_gems(self) -> List[Dict[str, Any]]:
        """Detect content with good engagement but low visibility."""
        df_copy = self.df.copy()
        
        # High engagement (top 40%), low views (bottom 40%)
        engagement_threshold = df_copy['engagement_rate'].quantile(0.60)
        views_threshold = df_copy['views'].quantile(0.40)
        
        gems = df_copy[
            (df_copy['engagement_rate'] >= engagement_threshold) &
            (df_copy['views'] <= views_threshold)
        ]
        
        return [
            {
                'id': row['id'],
                'title': row['title'],
                'topic': row['topic'],
                'format': row['format'],
                'views': int(row['views']),
                'engagement_rate': float(row['engagement_rate']),
                'conversions': int(row['conversions']),
                'opportunity': 'Amplify through promotion',
            }
            for _, row in gems.iterrows()
        ]
    
    def detect_declining_content(self) -> List[Dict[str, Any]]:
        """Detect content with declining metrics."""
        df_copy = self.df.copy()
        
        # Calculate decline percentage
        df_copy['views_decline'] = (df_copy['views'] - df_copy['previous_views']) / df_copy['previous_views']
        df_copy['engagement_decline'] = (df_copy['engagement_rate'] - df_copy['previous_engagement_rate']) / \
                                         df_copy['previous_engagement_rate']
        
        # Filter content with >20% decline
        declining = df_copy[
            (df_copy['views_decline'] < -0.20) |
            (df_copy['engagement_decline'] < -0.20)
        ]
        
        declining = declining.sort_values('views_decline')
        
        return [
            {
                'id': row['id'],
                'title': row['title'],
                'topic': row['topic'],
                'format': row['format'],
                'current_views': int(row['views']),
                'previous_views': int(row['previous_views']),
                'views_decline_pct': float(row['views_decline'] * 100),
                'current_engagement': float(row['engagement_rate']),
                'previous_engagement': float(row['previous_engagement_rate']),
                'engagement_decline_pct': float(row['engagement_decline'] * 100),
            }
            for _, row in declining.iterrows()
        ]
    
    def detect_emerging_topics(self) -> Dict[str, Any]:
        """Detect emerging topics with growth."""
        topic_stats = self.df.groupby('topic').agg({
            'views': 'sum',
            'previous_views': 'sum',
            'engagement_rate': 'mean',
            'previous_engagement_rate': 'mean',
            'id': 'count'
        }).rename(columns={'id': 'article_count'})
        
        topic_stats['views_growth'] = (
            (topic_stats['views'] - topic_stats['previous_views']) / topic_stats['previous_views']
        ) * 100
        
        topic_stats['engagement_growth'] = (
            (topic_stats['engagement_rate'] - topic_stats['previous_engagement_rate']) /
            topic_stats['previous_engagement_rate']
        ) * 100
        
        emerging = topic_stats[topic_stats['views_growth'] > 10].sort_values('views_growth', ascending=False)
        
        return {
            topic: {
                'article_count': int(row['article_count']),
                'total_views': int(row['views']),
                'previous_views': int(row['previous_views']),
                'views_growth_pct': float(row['views_growth']),
                'avg_engagement': float(row['engagement_rate']),
                'engagement_growth_pct': float(row['engagement_growth']),
            }
            for topic, row in emerging.iterrows()
        }
    
    def detect_search_opportunities(self) -> List[Dict[str, Any]]:
        """Detect topics with high search rank but low views."""
        # Good rank (<=10) but low views (bottom 30%)
        views_threshold = self.df['views'].quantile(0.30)
        
        opportunities = self.df[
            (self.df['search_rank'] <= 10) &
            (self.df['views'] <= views_threshold)
        ]
        
        opportunities = opportunities.sort_values('search_rank')
        
        return [
            {
                'id': row['id'],
                'title': row['title'],
                'topic': row['topic'],
                'format': row['format'],
                'search_rank': int(row['search_rank']),
                'views': int(row['views']),
                'engagement_rate': float(row['engagement_rate']),
                'opportunity': 'Improve on-page SEO and internal linking',
            }
            for _, row in opportunities.iterrows()
        ]
    
    def detect_content_gaps(self) -> List[Dict[str, Any]]:
        """Detect missing topic-format-audience combinations."""
        topics = self.df['topic'].unique()
        formats = self.df['format'].unique()
        audiences = self.df['audience_segment'].unique()
        
        existing_combos = set()
        for _, row in self.df.iterrows():
            existing_combos.add((row['topic'], row['format'], row['audience_segment']))
        
        gaps = []
        for topic in topics:
            for fmt in formats:
                for aud in audiences:
                    if (topic, fmt, aud) not in existing_combos:
                        # Check if this combination makes sense (not all topics need all formats)
                        topic_count = len(self.df[self.df['topic'] == topic])
                        if topic_count > 0:  # Topic exists
                            gaps.append({
                                'topic': topic,
                                'format': fmt,
                                'audience': aud,
                                'priority': 'High' if fmt == 'Tutorial' and aud == 'Beginner' else 'Medium',
                            })
        
        return gaps[:10]  # Return top 10 gaps
    
    def score_opportunities(self, opportunities: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Score opportunities using Bayesian-inspired scoring."""
        scored = []
        
        for opp in opportunities:
            # Base score on data richness
            score = 50
            
            # Boost for high-demand topics
            if opp.get('topic') in ['AI', 'Data Science']:
                score += 15
            
            # Boost for proven formats
            if opp.get('format') == 'Tutorial':
                score += 10
            
            # Boost for beginner audience (larger audience)
            if opp.get('audience') == 'Beginner':
                score += 10
            
            opp['opportunity_score'] = min(score, 100)
            scored.append(opp)
        
        return sorted(scored, key=lambda x: x['opportunity_score'], reverse=True)
    
    def compute_confidence(self, data: pd.DataFrame) -> Dict[str, Any]:
        """Compute confidence metrics based on sample size and variance."""
        sample_size = len(data)
        
        # Confidence based on sample size
        if sample_size < 5:
            confidence_level = 'Low'
        elif sample_size < 10:
            confidence_level = 'Medium'
        else:
            confidence_level = 'High'
        
        return {
            'sample_size': sample_size,
            'confidence_level': confidence_level,
            'confidence_score': min(sample_size / 10, 1.0),  # Max 100%
        }
    
    def format_analytical_summary(self) -> Dict[str, Any]:
        """Generate comprehensive analytical summary."""
        try:
            logger.info("Starting comprehensive analytical summary generation")
            summary = {
                'timestamp': datetime.now().isoformat(),
                'total_articles': len(self.df),
                'date_range': {
                    'start': str(self.df['publish_date'].min()),
                    'end': str(self.df['publish_date'].max()),
                },
                'overall_statistics': self.compute_statistics(self.df),
                'topic_segments': {
                    topic: {
                        'count': len(group),
                        'stats': self.compute_statistics(group),
                    }
                    for topic, group in self.segment_by_topic().items()
                },
                'format_segments': {
                    fmt: {
                        'count': len(group),
                        'stats': self.compute_statistics(group),
                    }
                    for fmt, group in self.segment_by_format().items()
                },
                'audience_segments': {
                    aud: {
                        'count': len(group),
                        'stats': self.compute_statistics(group),
                    }
                    for aud, group in self.segment_by_audience().items()
                },
                'channel_segments': {
                    ch: {
                        'count': len(group),
                        'stats': self.compute_statistics(group),
                    }
                    for ch, group in self.segment_by_channel().items()
                },
                'top_performers': self.detect_top_performers(),
                'bottom_performers': self.detect_bottom_performers(),
                'hidden_gems': self.detect_hidden_gems(),
                'declining_content': self.detect_declining_content(),
                'emerging_topics': self.detect_emerging_topics(),
                'search_opportunities': self.detect_search_opportunities(),
                'content_gaps': self.detect_content_gaps(),
                'confidence': self.compute_confidence(self.df),
            }

            logger.info(f"✓ Analytical summary generated: {summary['total_articles']} articles analyzed")
            return summary
        except Exception as e:
            logger.error(f"Failed to generate analytical summary: {str(e)}")
            raise


def load_dataset(filepath: str = "data/content_dataset.csv") -> pd.DataFrame:
    """Load dataset from file."""
    return pd.read_csv(filepath)


if __name__ == "__main__":
    engine = AnalysisEngine()
    summary = engine.format_analytical_summary()
    print("Analysis complete!")
    print(f"Total articles analyzed: {summary['total_articles']}")
    print(f"Top performers: {len(summary['top_performers'])}")
    print(f"Bottom performers: {len(summary['bottom_performers'])}")
    print(f"Hidden gems: {len(summary['hidden_gems'])}")
    print(f"Declining content: {len(summary['declining_content'])}")
