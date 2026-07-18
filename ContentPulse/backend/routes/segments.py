"""
Segments route - Breakdown of metrics by topic, format, audience, channel
"""
from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from datetime import datetime

from backend.services.analysis_engine import AnalysisEngine
from backend.utils.helpers import log_request, log_error

router = APIRouter(prefix="/segments", tags=["segments"])


@router.get("")
async def get_segments() -> Dict[str, Any]:
    """
    Get segmented metrics breakdown:
    - By topic (AI, SEO, Marketing, etc.)
    - By format (Tutorial, Listicle, Opinion, Video, Case Study)
    - By audience (Beginner, Intermediate, Enterprise)
    - By channel (Blog, LinkedIn, Newsletter, YouTube)
    - By content length
    """
    log_request("/segments", "GET")
    
    try:
        engine = AnalysisEngine()
        
        # Get segments
        topic_segments = engine.segment_by_topic()
        format_segments = engine.segment_by_format()
        audience_segments = engine.segment_by_audience()
        channel_segments = engine.segment_by_channel()
        length_segments = engine.segment_by_length()
        
        # Format response
        segments = {
            'timestamp': datetime.now().isoformat(),
            'topics': {
                topic: {
                    'count': len(group),
                    'avg_views': int(group['views'].mean()),
                    'avg_engagement': float(group['engagement_rate'].mean()),
                    'avg_conversions': int(group['conversions'].mean()),
                    'avg_search_rank': int(group['search_rank'].mean()),
                    'total_views': int(group['views'].sum()),
                    'total_conversions': int(group['conversions'].sum()),
                }
                for topic, group in topic_segments.items()
            },
            'formats': {
                fmt: {
                    'count': len(group),
                    'avg_views': int(group['views'].mean()),
                    'avg_engagement': float(group['engagement_rate'].mean()),
                    'avg_conversions': int(group['conversions'].mean()),
                    'avg_search_rank': int(group['search_rank'].mean()),
                    'total_views': int(group['views'].sum()),
                    'total_conversions': int(group['conversions'].sum()),
                }
                for fmt, group in format_segments.items()
            },
            'audiences': {
                audience: {
                    'count': len(group),
                    'avg_views': int(group['views'].mean()),
                    'avg_engagement': float(group['engagement_rate'].mean()),
                    'avg_conversions': int(group['conversions'].mean()),
                    'avg_search_rank': int(group['search_rank'].mean()),
                    'total_views': int(group['views'].sum()),
                    'total_conversions': int(group['conversions'].sum()),
                }
                for audience, group in audience_segments.items()
            },
            'channels': {
                channel: {
                    'count': len(group),
                    'avg_views': int(group['views'].mean()),
                    'avg_engagement': float(group['engagement_rate'].mean()),
                    'avg_conversions': int(group['conversions'].mean()),
                    'avg_search_rank': int(group['search_rank'].mean()),
                    'total_views': int(group['views'].sum()),
                    'total_conversions': int(group['conversions'].sum()),
                }
                for channel, group in channel_segments.items()
            },
            'content_length': {
                length: {
                    'count': len(group),
                    'avg_views': int(group['views'].mean()),
                    'avg_engagement': float(group['engagement_rate'].mean()),
                    'avg_conversions': int(group['conversions'].mean()),
                    'avg_word_count': int(group['word_count'].mean()),
                }
                for length, group in length_segments.items()
            }
        }
        
        return segments
    
    except Exception as e:
        log_error("/segments", e)
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
