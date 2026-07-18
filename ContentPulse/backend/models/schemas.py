"""
Pydantic models for ContentPulse API requests and responses.
"""
from pydantic import BaseModel, Field, field_validator
from typing import Dict, List, Any, Optional
from datetime import datetime


# ============================================================================
# REQUEST MODELS
# ============================================================================

class ChatRequest(BaseModel):
    """Chat question request."""
    question: str = Field(
        ...,
        min_length=5,
        max_length=500,
        description="User question about content performance"
    )

    @field_validator('question')
    @classmethod
    def question_not_empty(cls, v):
        """Validate question is not just whitespace."""
        if not v or not v.strip():
            raise ValueError("Question cannot be empty or whitespace")
        return v.strip()


class ReportRequest(BaseModel):
    """Report generation request."""
    include_metadata: bool = Field(default=True, description="Include metadata in report")
    include_methodology: bool = Field(default=True, description="Include methodology section")


class AgentRunRequest(BaseModel):
    """Agent run request."""
    verbose: bool = Field(default=False, description="Include detailed workflow steps")


# ============================================================================
# RESPONSE MODELS
# ============================================================================

class MetricsData(BaseModel):
    """Base metrics model."""
    views: int = Field(ge=0, description="Number of views")
    engagement_rate: float = Field(ge=0, le=1, description="Engagement rate (0-1)")
    conversions: int = Field(ge=0, description="Number of conversions")
    avg_time_on_page: float = Field(ge=0, description="Average time on page in seconds")
    search_rank: int = Field(ge=1, description="Search rank position")


class ContentArticle(BaseModel):
    """Content article model."""
    id: str = Field(..., min_length=1, description="Unique content identifier")
    title: str = Field(..., min_length=1, description="Content title")
    topic: str = Field(..., min_length=1, description="Content topic")
    format: str = Field(..., min_length=1, description="Content format")
    channel: str = Field(..., min_length=1, description="Publication channel")
    audience_segment: str = Field(..., min_length=1, description="Target audience")
    views: int = Field(ge=0, description="Number of views")
    engagement_rate: float = Field(ge=0, le=1, description="Engagement rate (0-1)")
    conversions: int = Field(ge=0, description="Number of conversions")
    search_rank: int = Field(ge=1, description="Search rank position")


class SegmentStats(BaseModel):
    """Statistics for a data segment."""
    count: int = Field(ge=0, description="Number of items in segment")
    stats: Dict[str, Any] = Field(default_factory=dict, description="Detailed statistics")


class TopPerformer(BaseModel):
    """Top performing content."""
    id: str = Field(..., min_length=1, description="Content identifier")
    title: str = Field(..., min_length=1, description="Content title")
    topic: str = Field(..., min_length=1, description="Topic area")
    format: str = Field(..., min_length=1, description="Content format")
    views: int = Field(ge=0, description="Number of views")
    engagement_rate: float = Field(ge=0, le=1, description="Engagement rate")
    conversions: int = Field(ge=0, description="Number of conversions")
    performance_score: float = Field(ge=0, le=1, description="Computed performance score")


class DashboardResponse(BaseModel):
    """Dashboard overview response."""
    timestamp: str = Field(..., description="Response timestamp")
    total_articles: int = Field(ge=0, description="Total number of articles analyzed")
    overall_statistics: Dict[str, Any] = Field(description="Overall performance statistics")
    top_performers: List[TopPerformer] = Field(description="Top 5 performing content")
    bottom_performers: List[TopPerformer] = Field(description="Bottom 5 performing content")
    trending_topics: List[str] = Field(description="Trending topic areas")
    key_metrics: Dict[str, float] = Field(description="Key performance indicators")


class SegmentsResponse(BaseModel):
    """Segments breakdown response."""
    timestamp: str = Field(..., description="Response timestamp")
    topic_segments: Dict[str, SegmentStats] = Field(description="Breakdown by topic")
    format_segments: Dict[str, SegmentStats] = Field(description="Breakdown by format")
    audience_segments: Dict[str, SegmentStats] = Field(description="Breakdown by audience")
    channel_segments: Dict[str, SegmentStats] = Field(description="Breakdown by channel")


class ChatResponse(BaseModel):
    """Chat response."""
    question: str = Field(..., description="Original question")
    answer: str = Field(..., description="Generated answer")
    confidence: float = Field(ge=0, le=1, description="Confidence score")
    key_insights: List[str] = Field(description="Key insights from answer")
    recommendations: List[str] = Field(description="Actionable recommendations")


class ActionItem(BaseModel):
    """Single action item in a plan."""
    action_type: str = Field(..., description="Type of action")
    title: str = Field(..., description="Action title")
    priority: int = Field(ge=1, le=5, description="Priority level (1-5)")
    confidence: float = Field(ge=0, le=1, description="Confidence in action")
    business_reasoning: str = Field(..., description="Why this action matters")


class AgentRunResponse(BaseModel):
    """Agent run response - full workflow."""
    timestamp: str = Field(..., description="Response timestamp")
    observations: Dict[str, Any] = Field(description="Observed data patterns")
    analysis: Dict[str, Any] = Field(description="Analytical insights")
    reasoning: Dict[str, Any] = Field(description="Reasoning about findings")
    action_plan: Dict[str, Any] = Field(description="Recommended action plan")
    recommended_content: List[Dict[str, Any]] = Field(description="Content recommendations")
    priority_actions: List[Dict[str, Any]] = Field(description="Top priority actions")
    confidence_score: float = Field(ge=0, le=1, description="Overall confidence")


class ReportResponse(BaseModel):
    """Editorial report response."""
    timestamp: str = Field(..., description="Report generation timestamp")
    metadata: Dict[str, str] = Field(description="Report metadata")
    executive_summary: str = Field(..., description="Executive summary")
    performance_highlights: Dict[str, Any] = Field(description="Top performance metrics")
    key_risks: Dict[str, Any] = Field(description="Identified risks")
    action_recommendations: Dict[str, Any] = Field(description="Recommended actions")
    content_gaps: Dict[str, Any] = Field(description="Content opportunity gaps")
    methodology: Dict[str, Any] = Field(description="Methodology and approach")


class ErrorResponse(BaseModel):
    """Error response."""
    error: str = Field(..., description="Error type/title")
    detail: str = Field(..., description="Detailed error message")
    timestamp: str = Field(..., description="Error timestamp")
    status_code: Optional[int] = Field(default=None, description="HTTP status code")
