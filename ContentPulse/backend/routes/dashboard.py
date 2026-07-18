"""
Dashboard route - Overview metrics and key insights
"""
from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from datetime import datetime

from backend.services.analysis_engine import AnalysisEngine
from backend.utils.helpers import log_request, log_error

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("")
async def get_dashboard() -> Dict[str, Any]:
    """
    Get dashboard overview with:
    - Overall metrics (views, engagement, conversions)
    - Top performers
    - Bottom performers
    - Trending topics
    - Key performance indicators
    """
    log_request("/dashboard", "GET")
    
    try:
        engine = AnalysisEngine()
        analysis = engine.format_analytical_summary()
        
        # Calculate KPIs
        stats = analysis.get('overall_statistics', {})
        
        dashboard = {
            'timestamp': datetime.now().isoformat(),
            'overview': {
                'total_articles': analysis['total_articles'],
                'date_range': analysis['date_range'],
            },
            'key_metrics': {
                'avg_views': int(stats.get('views', {}).get('mean', 0)),
                'median_views': int(stats.get('views', {}).get('median', 0)),
                'avg_engagement_rate': float(stats.get('engagement_rate', {}).get('mean', 0)),
                'avg_conversions': int(stats.get('conversions', {}).get('mean', 0)),
                'avg_search_rank': int(stats.get('search_rank', {}).get('mean', 0)),
                'avg_time_on_page': float(stats.get('avg_time_on_page', {}).get('mean', 0)),
            },
            'top_performers': analysis['top_performers'][:5],
            'bottom_performers': analysis['bottom_performers'][:5],
            'trending_topics': list(analysis['emerging_topics'].keys())[:5],
            'summary_statistics': {
                'topic_segments': {
                    topic: seg['count']
                    for topic, seg in analysis['topic_segments'].items()
                },
                'format_distribution': {
                    fmt: seg['count']
                    for fmt, seg in analysis['format_segments'].items()
                },
                'audience_segments': {
                    aud: seg['count']
                    for aud, seg in analysis['audience_segments'].items()
                },
                'channel_distribution': {
                    ch: seg['count']
                    for ch, seg in analysis['channel_segments'].items()
                },
            },
            'alerts': {
                'declining_content_count': len(analysis['declining_content']),
                'hidden_gems_count': len(analysis['hidden_gems']),
                'search_gaps_count': len(analysis['search_opportunities']),
            }
        }
        
        return dashboard
    
    except Exception as e:
        log_error("/dashboard", e)
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
