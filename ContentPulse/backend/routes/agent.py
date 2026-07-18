"""
Agent route - Full AI Agent workflow (Observe → Analyze → Reason → Plan → Act)
"""
from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from datetime import datetime

from backend.services.analysis_engine import AnalysisEngine
from backend.services.planning_engine import PlanningEngine
from backend.services.claude_service import ClaudeService
from backend.services.report_generator import ReportGenerator
from backend.utils.helpers import log_request, log_error, create_error_response

router = APIRouter(prefix="/agent", tags=["agent"])


@router.post("/run")
async def run_agent() -> Dict[str, Any]:
    """
    Run full AI Agent workflow:
    1. OBSERVE: Load and analyze data
    2. ANALYZE: Compute metrics and identify patterns
    3. REASON: Apply Claude reasoning to find opportunities
    4. PLAN: Generate editorial action plan
    5. ACT: Create recommendations
    
    Returns comprehensive workflow results with observations, insights, reasoning, and actions.
    """
    log_request("/agent/run", "POST")
    
    try:
        # PHASE 1: OBSERVE - Load dataset and basic observations
        engine = AnalysisEngine()
        observations = {
            'timestamp': datetime.now().isoformat(),
            'total_articles': len(engine.df),
            'date_range': {
                'start': engine.df['publish_date'].min(),
                'end': engine.df['publish_date'].max(),
            },
            'channels': list(engine.df['channel'].unique()),
            'topics': list(engine.df['topic'].unique()),
            'formats': list(engine.df['format'].unique()),
            'audience_segments': list(engine.df['audience_segment'].unique()),
        }
        
        # PHASE 2: ANALYZE - Run comprehensive analysis
        analysis = engine.format_analytical_summary()
        
        # Extract key insights from analysis
        analysis_insights = {
            'top_performers_count': len(analysis['top_performers']),
            'bottom_performers_count': len(analysis['bottom_performers']),
            'hidden_gems_count': len(analysis['hidden_gems']),
            'declining_content_count': len(analysis['declining_content']),
            'emerging_topics': list(analysis['emerging_topics'].keys()),
            'search_opportunities_count': len(analysis['search_opportunities']),
            'content_gaps_count': len(analysis['content_gaps']),
        }
        
        # PHASE 3: REASON - Apply Claude reasoning
        try:
            claude_service = ClaudeService()
            reasoning = claude_service.reasoning_over_analysis(analysis)
        except Exception as e:
            log_error("/agent/run", e, "Claude service unavailable, proceeding with deterministic reasoning")
            reasoning = {
                'executive_summary': ['Deterministic analysis complete - top performers identified', 
                                    'Declining content detected and flagged for refresh',
                                    'Content gaps identified for new creation'],
                'strategic_reasoning': 'Analysis shows clear performance patterns. Invest in proven formats while refreshing underperformers.',
                'opportunities': analysis_insights,
                'recommendations': ['Continue high-performing formats', 'Refresh declining content', 'Create new content for identified gaps'],
            }
        
        # PHASE 4: PLAN - Generate action plan
        planner = PlanningEngine(analysis)
        action_plan = planner.editorial_action_plan()
        
        # PHASE 5: ACT - Create recommendations
        recommended_content = []
        
        # Recommendation 1: Continue with top performers
        for performer in analysis['top_performers'][:2]:
            recommended_content.append({
                'action': 'Continue',
                'content_id': performer['id'],
                'title': performer['title'],
                'reasoning': f"Top-performing {performer['format']} with {performer['engagement_rate']:.2%} engagement",
                'priority': 5,
                'expected_impact': 'Maintain audience growth and conversion momentum',
            })
        
        # Recommendation 2: Refresh declining content
        for content in analysis['declining_content'][:2]:
            recommended_content.append({
                'action': 'Refresh',
                'content_id': content['id'],
                'title': content['title'],
                'reasoning': f"Views declined {abs(content['views_decline_pct']):.1f}%, update with fresh information",
                'priority': 4,
                'expected_impact': f"Recover {abs(content['views_decline_pct']):.1f}% of lost traffic",
            })
        
        # Recommendation 3: Create new content for gaps
        for gap in analysis['content_gaps'][:2]:
            recommended_content.append({
                'action': 'Create',
                'topic': gap['topic'],
                'format': gap['format'],
                'audience': gap['audience'],
                'reasoning': f"Strategic gap: {gap['format']} for {gap['audience']} on {gap['topic']}",
                'priority': 3,
                'expected_impact': 'Capture new audience segment and increase content relevance',
            })
        
        # Get top priority actions from action plan
        priority_actions = [
            {
                'action_type': a['action_type'],
                'title': a['title'],
                'priority': a['priority'],
                'reasoning': a['business_reasoning'],
                'confidence': a['confidence'],
            }
            for a in action_plan['actions'][:5]
        ]
        
        # Calculate overall confidence
        action_confidence_scores = [a.get('confidence', 0.7) for a in action_plan['actions']]
        overall_confidence = sum(action_confidence_scores) / len(action_confidence_scores) if action_confidence_scores else 0.75
        
        response = {
            'timestamp': datetime.now().isoformat(),
            'workflow': {
                'observe': observations,
                'analyze': analysis_insights,
                'reason': reasoning,
                'plan': {
                    'total_actions': action_plan['total_actions'],
                    'summary': action_plan['summary_statistics'],
                },
                'act': {
                    'recommended_content': recommended_content,
                    'priority_actions': priority_actions,
                }
            },
            'observations': observations,
            'analysis': analysis_insights,
            'reasoning': reasoning,
            'action_plan': action_plan,
            'recommended_content': recommended_content,
            'priority_actions': priority_actions,
            'priority_score': 95,  # Overall priority to execute plan
            'confidence_score': overall_confidence,
        }
        
        return response
    
    except Exception as e:
        log_error("/agent/run", e)
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
