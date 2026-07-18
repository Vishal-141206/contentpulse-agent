"""
Planning Engine for ContentPulse
Converts analytical insights into actionable editorial decisions.
"""
from typing import Dict, List, Any
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import pandas as pd
from backend.utils.helpers import configure_logger


logger = configure_logger(__name__)


class ActionType(Enum):
    """Types of editorial actions."""
    CONTINUE = "continue"
    STOP = "stop"
    REFRESH = "refresh"
    IMPROVE = "improve"
    EXPERIMENT = "experiment"
    CREATE = "create"


@dataclass
class EditorialAction:
    """Editorial action with supporting metrics."""
    action_type: ActionType
    title: str
    description: str
    priority: int  # 1-5, 5 being highest
    supporting_metrics: Dict[str, Any]
    business_reasoning: str
    expected_impact: Dict[str, Any]
    confidence: float  # 0-1


class PlanningEngine:
    """Converts analysis into editorial action plan."""

    def __init__(self, analytical_summary: Dict[str, Any], dataset_path: str = "data/content_dataset.csv"):
        """Initialize planning engine with analytical summary."""
        try:
            logger.debug("Initializing planning engine")
            if not analytical_summary:
                raise ValueError("Analytical summary cannot be empty")
            self.summary = analytical_summary
            if not Path(dataset_path).exists():
                raise FileNotFoundError(f"Dataset not found at {dataset_path}")
            self.df = pd.read_csv(dataset_path)
            if self.df.empty:
                raise ValueError("Dataset is empty")
            self.actions: List[EditorialAction] = []
            logger.info(f"✓ Planning engine initialized")
        except FileNotFoundError as e:
            logger.error(f"Dataset file not found: {str(e)}")
            raise
        except ValueError as e:
            logger.error(f"Invalid planning engine input: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Failed to initialize planning engine: {str(e)}")
            raise
    
    def editorial_action_plan(self) -> Dict[str, Any]:
        """Generate comprehensive editorial action plan."""
        try:
            logger.info("Generating editorial action plan")
            self.actions = []

            # 1. Continue: Top performers
            self._plan_continue()

            # 2. Stop: Bottom performers
            self._plan_stop()

            # 3. Refresh: Declining content
            self._plan_refresh()

            # 4. Improve: Mediocre content
            self._plan_improve()

            # 5. Experiment: New format-topic combos
            self._plan_experiment()

            # 6. Create: New articles based on gaps and trends
            self._plan_create()

            # Rank by business value
            ranked_actions = self._rank_by_business_value()

            result = {
                'timestamp': self.summary.get('timestamp', ''),
                'total_actions': len(ranked_actions),
                'actions': ranked_actions,
                'summary_statistics': {
                    'continue_count': len([a for a in ranked_actions if a['action_type'] == 'continue']),
                    'stop_count': len([a for a in ranked_actions if a['action_type'] == 'stop']),
                    'refresh_count': len([a for a in ranked_actions if a['action_type'] == 'refresh']),
                    'improve_count': len([a for a in ranked_actions if a['action_type'] == 'improve']),
                    'experiment_count': len([a for a in ranked_actions if a['action_type'] == 'experiment']),
                    'create_count': len([a for a in ranked_actions if a['action_type'] == 'create']),
                },
            }

            logger.info(f"✓ Editorial action plan generated: {result['total_actions']} actions")
            return result
        except Exception as e:
            logger.error(f"Failed to generate editorial action plan: {str(e)}")
            raise
    
    def _plan_continue(self) -> None:
        """Plan to continue with top performers."""
        for performer in self.summary.get('top_performers', [])[:3]:
            action = {
                'action_type': 'continue',
                'content_id': performer['id'],
                'title': performer['title'],
                'description': f"Continue investing in this top-performing {performer['format']} about {performer['topic']}",
                'priority': 5,
                'supporting_metrics': {
                    'current_views': performer['views'],
                    'engagement_rate': performer['engagement_rate'],
                    'conversions': performer['conversions'],
                    'performance_score': performer['performance_score'],
                },
                'business_reasoning': "This content consistently outperforms peers across all key metrics. "
                                      "Maintain editorial focus and consider expanding this content series.",
                'expected_impact': {
                    'views_growth_pct': 15,
                    'engagement_growth_pct': 10,
                    'conversions_growth_pct': 20,
                },
                'confidence': 0.95,
            }
            self.actions.append(action)
    
    def _plan_stop(self) -> None:
        """Plan to stop poorly performing content."""
        for performer in self.summary.get('bottom_performers', [])[:2]:
            action = {
                'action_type': 'stop',
                'content_id': performer['id'],
                'title': performer['title'],
                'description': f"Consider discontinuing or completely overhauling this {performer['format']}",
                'priority': 4,
                'supporting_metrics': {
                    'current_views': performer['views'],
                    'engagement_rate': performer['engagement_rate'],
                    'conversions': performer['conversions'],
                    'performance_score': performer['performance_score'],
                },
                'business_reasoning': "This content underperforms across engagement, views, and conversions. "
                                      "Resources could be better allocated. Consider removing from rotation or "
                                      "performing a complete content refresh.",
                'expected_impact': {
                    'resource_savings_pct': 100,
                    'team_capacity_freed': 1,
                },
                'confidence': 0.85,
            }
            self.actions.append(action)
    
    def _plan_refresh(self) -> None:
        """Plan to refresh declining content."""
        for content in self.summary.get('declining_content', [])[:3]:
            action = {
                'action_type': 'refresh',
                'content_id': content['id'],
                'title': content['title'],
                'description': f"Refresh and update this {content['topic']} {content['format']}",
                'priority': 4,
                'supporting_metrics': {
                    'views_decline_pct': content['views_decline_pct'],
                    'engagement_decline_pct': content['engagement_decline_pct'],
                    'current_views': content['current_views'],
                    'previous_views': content['previous_views'],
                },
                'business_reasoning': f"Views have declined {abs(content['views_decline_pct']):.1f}% and engagement "
                                      f"{abs(content['engagement_decline_pct']):.1f}%. Content may be outdated. "
                                      f"Update with fresh data, examples, and improve formatting.",
                'expected_impact': {
                    'views_recovery_pct': 30,
                    'engagement_recovery_pct': 25,
                },
                'confidence': 0.75,
            }
            self.actions.append(action)
    
    def _plan_improve(self) -> None:
        """Plan to improve mediocre content."""
        # Find content with moderate performance
        df_copy = self.df.copy()
        df_copy['engagement_percentile'] = df_copy['engagement_rate'].rank(pct=True)
        
        mediocre = df_copy[
            (df_copy['engagement_percentile'] >= 0.3) &
            (df_copy['engagement_percentile'] <= 0.6)
        ].head(2)
        
        for _, content in mediocre.iterrows():
            action = {
                'action_type': 'improve',
                'content_id': content['id'],
                'title': content['title'],
                'description': f"Improve headline, visuals, and CTA for this {content['format']}",
                'priority': 3,
                'supporting_metrics': {
                    'current_views': int(content['views']),
                    'engagement_rate': float(content['engagement_rate']),
                    'conversions': int(content['conversions']),
                },
                'business_reasoning': "This content has moderate performance with untapped potential. "
                                      "Optimize headline, improve formatting, add visuals, and strengthen CTAs.",
                'expected_impact': {
                    'engagement_growth_pct': 20,
                    'conversions_growth_pct': 15,
                },
                'confidence': 0.70,
            }
            self.actions.append(action)
    
    def _plan_experiment(self) -> None:
        """Plan experiments with new formats and topics."""
        # Experiment with emerging topic in proven format
        emerging_topics = list(self.summary.get('emerging_topics', {}).keys())
        
        if emerging_topics:
            topic = emerging_topics[0]
            action = {
                'action_type': 'experiment',
                'topic': topic,
                'title': f"Experiment: Expand {topic} content in new formats",
                'description': f"Test new content formats for emerging {topic} topic",
                'priority': 3,
                'supporting_metrics': {
                    'topic': topic,
                    'growth_opportunity': self.summary.get('emerging_topics', {}).get(topic, {}),
                },
                'business_reasoning': f"{topic} is an emerging topic with strong growth. "
                                      "Test content in underutilized formats (e.g., Video or Webinar) "
                                      "to capture growing demand.",
                'expected_impact': {
                    'reach_growth_pct': 40,
                    'audience_diversification': 'Medium',
                },
                'confidence': 0.65,
            }
            self.actions.append(action)
    
    def _plan_create(self) -> None:
        """Plan new content creation."""
        # Recommendation 1: Based on hidden gems (amplify what works)
        hidden_gems = self.summary.get('hidden_gems', [])
        if hidden_gems:
            gem = hidden_gems[0]
            action = {
                'action_type': 'create',
                'type': 'series_expansion',
                'title': f"Create series: Expand on {gem['topic']} {gem['format']}",
                'description': f"Create 3-5 articles in {gem['topic']} {gem['format']} series",
                'priority': 4,
                'supporting_metrics': {
                    'proven_format': gem['format'],
                    'proven_topic': gem['topic'],
                    'existing_engagement': gem['engagement_rate'],
                },
                'business_reasoning': "This is a hidden gem with proven engagement but low visibility. "
                                      "Create a series to capitalize on audience interest and boost visibility.",
                'expected_impact': {
                    'reach_multiplication': 3,
                    'engagement_consistency': 'High',
                },
                'confidence': 0.80,
            }
            self.actions.append(action)
        
        # Recommendation 2: Search opportunity
        search_opps = self.summary.get('search_opportunities', [])
        if search_opps:
            opp = search_opps[0]
            action = {
                'action_type': 'create',
                'type': 'seo_expansion',
                'title': f"Create supporting content: {opp['topic']} depth",
                'description': f"Create 2-3 supporting articles to capture long-tail search traffic",
                'priority': 3,
                'supporting_metrics': {
                    'topic': opp['topic'],
                    'search_rank': opp['search_rank'],
                    'untapped_views': opp['views'],
                },
                'business_reasoning': f"This topic ranks well ({opp['search_rank']}) but has low views. "
                                      "Create supporting long-tail content to capture related search queries.",
                'expected_impact': {
                    'organic_traffic_growth': 50,
                    'search_visibility': 'High',
                },
                'confidence': 0.72,
            }
            self.actions.append(action)
    
    def _rank_by_business_value(self) -> List[Dict[str, Any]]:
        """Rank actions by business value (views × engagement × conversions)."""
        ranked = []
        
        for action in self.actions:
            # Calculate business value score
            if action['action_type'] == 'continue':
                metrics = action['supporting_metrics']
                # Handle both 'views' and 'current_views' keys
                views = metrics.get('current_views') or metrics.get('views', 0)
                bv = (views * metrics['engagement_rate'] * metrics['conversions']) / 1000
            elif action['action_type'] == 'stop':
                bv = 0  # Stopping has neutral business value (risk mitigation)
            elif action['action_type'] == 'refresh':
                bv = action['priority'] * 100
            else:
                bv = action['priority'] * 50
            
            action['business_value_score'] = min(bv / 100, 100)  # Normalize to 100
            ranked.append(action)
        
        # Sort by priority first, then business value
        ranked.sort(key=lambda x: (x['priority'], x['business_value_score']), reverse=True)
        
        return ranked


def generate_action_plan(analytical_summary: Dict[str, Any], dataset_path: str = "data/content_dataset.csv") -> Dict[str, Any]:
    """Generate editorial action plan from analytical summary."""
    engine = PlanningEngine(analytical_summary, dataset_path)
    return engine.editorial_action_plan()


if __name__ == "__main__":
    from analysis_engine import AnalysisEngine
    
    # Generate analysis first
    analysis_engine = AnalysisEngine()
    summary = analysis_engine.format_analytical_summary()
    
    # Generate action plan
    planner = PlanningEngine(summary)
    plan = planner.editorial_action_plan()
    
    print("Action Plan Generated!")
    print(f"Total actions: {plan['total_actions']}")
    print(f"Summary: {plan['summary_statistics']}")
