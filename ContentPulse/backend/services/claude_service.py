"""
Claude Service for ContentPulse
Interfaces with Anthropic Claude for reasoning and strategic recommendations.
Critical constraint: Claude only receives aggregated metrics and summaries, NEVER raw data rows.
No hallucinations - all recommendations grounded in actual data.
"""
import os
from typing import Dict, Any, List, Optional
import json
from anthropic import Anthropic
from backend.utils.helpers import configure_logger


logger = configure_logger(__name__)


class ClaudeService:
    """Service for Claude integration with safety constraints."""

    def __init__(self, api_key: str = None):
        """Initialize Claude service."""
        try:
            logger.debug("Initializing Claude service")
            api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
            if not api_key:
                raise ValueError("ANTHROPIC_API_KEY environment variable not set")

            self.client = Anthropic()
            self.model = "claude-3-5-sonnet-20241022"
            logger.info("✓ Claude service initialized")
        except ValueError as e:
            logger.error(f"Configuration error: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Failed to initialize Claude service: {str(e)}")
            raise
    
    def reasoning_over_analysis(self, analytical_summary: Dict[str, Any]) -> Dict[str, Any]:
        """
        Apply Claude reasoning to analytical summary.
        Input: Aggregated metrics only (NO raw data rows).
        Output: Executive summary, reasoning, opportunities.
        """
        try:
            logger.debug("Starting Claude reasoning over analysis")

            if not analytical_summary:
                raise ValueError("Analytical summary cannot be empty")

            # Prepare safe summary data
            safe_summary = {
                'total_articles': analytical_summary.get('total_articles', 0),
                'overall_statistics': analytical_summary.get('overall_statistics', {}),
                'topic_segments': {
                    topic: {
                        'count': seg.get('count', 0),
                        'stats': seg.get('stats', {}),
                    }
                    for topic, seg in analytical_summary.get('topic_segments', {}).items()
                },
                'format_segments': {
                    fmt: {
                        'count': seg.get('count', 0),
                        'stats': seg.get('stats', {}),
                    }
                    for fmt, seg in analytical_summary.get('format_segments', {}).items()
                },
                'audience_segments': {
                    aud: {
                        'count': seg.get('count', 0),
                        'stats': seg.get('stats', {}),
                    }
                    for aud, seg in analytical_summary.get('audience_segments', {}).items()
                },
                'top_performers_count': len(analytical_summary.get('top_performers', [])),
                'bottom_performers_count': len(analytical_summary.get('bottom_performers', [])),
                'hidden_gems_count': len(analytical_summary.get('hidden_gems', [])),
                'declining_content_count': len(analytical_summary.get('declining_content', [])),
                'emerging_topics': list(analytical_summary.get('emerging_topics', {}).keys()),
                'search_opportunities_count': len(analytical_summary.get('search_opportunities', [])),
                'content_gaps_count': len(analytical_summary.get('content_gaps', [])),
            }

            prompt = f"""You are an expert editorial strategist analyzing content performance data.

Based on the following aggregated analytics summary, provide:
1. Executive summary of key findings (3-4 bullet points)
2. Strategic reasoning explaining what the data reveals
3. Top 3 immediate opportunities for improvement
4. High-level recommendations (without creating new facts)

Data Summary:
{json.dumps(safe_summary, indent=2)}

Provide analysis in JSON format with keys: executive_summary, strategic_reasoning, opportunities, recommendations.
Do not hallucinate numbers or metrics. Only reference the provided data.
Keep analysis grounded and actionable."""

            logger.debug("Calling Claude API for reasoning")
            message = self.client.messages.create(
                model=self.model,
                max_tokens=1500,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            response_text = message.content[0].text

            # Extract JSON from response
            try:
                # Try to parse JSON directly
                result = json.loads(response_text)
                logger.info("✓ Claude reasoning completed successfully")
            except json.JSONDecodeError:
                logger.warning("Claude response was not valid JSON, using fallback structure")
                # If not valid JSON, return structured response
                result = {
                    'executive_summary': [response_text[:200]],
                    'strategic_reasoning': response_text,
                    'opportunities': [],
                    'recommendations': [],
                }

            return result
        except ValueError as e:
            logger.error(f"Validation error in reasoning: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Failed to perform reasoning over analysis: {str(e)}")
            raise
    
    def answer_question(self, question: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Answer a question about content performance using Claude reasoning.

        Args:
            question: User's question about the content
            context: Relevant aggregated metrics and statistics

        Returns:
            Grounded answer with supporting evidence
        """
        try:
            logger.debug(f"Answering question: {question[:50]}...")

            if not question or not question.strip():
                raise ValueError("Question cannot be empty")
            if not context:
                raise ValueError("Context cannot be empty")

            prompt = f"""You are a content analytics expert answering a question about editorial performance.

User Question: {question}

Relevant Context (aggregated data only):
{json.dumps(context, indent=2)}

Provide a comprehensive answer that:
1. Directly addresses the question
2. Cites specific metrics from the provided context
3. Includes actionable recommendations
4. Never invents data or metrics

Format response as JSON with keys: answer, supporting_evidence, recommendations.
Do not hallucinate. Only use provided data."""

            logger.debug("Calling Claude API to answer question")
            message = self.client.messages.create(
                model=self.model,
                max_tokens=1000,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            response_text = message.content[0].text

            try:
                result = json.loads(response_text)
                logger.info("✓ Question answered successfully")
            except json.JSONDecodeError:
                logger.warning("Claude response was not valid JSON, using fallback structure")
                result = {
                    'answer': response_text,
                    'supporting_evidence': [],
                    'recommendations': [],
                }

            return result
        except ValueError as e:
            logger.error(f"Validation error in answer_question: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Failed to answer question: {str(e)}")
            raise
    
    def strategic_recommendation(self, action_plan: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate narrative explanation of action plan.

        Args:
            action_plan: Editorial action plan with prioritized actions

        Returns:
            Strategic narrative grounded in plan data
        """
        try:
            logger.debug("Generating strategic recommendation")

            if not action_plan:
                raise ValueError("Action plan cannot be empty")

            # Extract key actions (top 5)
            actions = action_plan.get('actions', [])[:5]

            if not actions:
                logger.warning("No actions found in action plan")
                return {
                    'narrative': 'No actionable recommendations at this time.',
                    'key_priorities': [],
                    'success_metrics': [],
                    'risk_factors': [],
                }

            actions_summary = [
                {
                    'type': a.get('action_type', 'unknown'),
                    'title': a.get('title', 'Untitled'),
                    'priority': a.get('priority', 3),
                    'reasoning': a.get('business_reasoning', ''),
                }
                for a in actions
            ]

            prompt = f"""You are an editorial strategist creating a strategic narrative for content leadership.

Based on the following action plan:
{json.dumps(actions_summary, indent=2)}

Provide:
1. Strategic narrative (2-3 paragraphs) explaining the editorial direction
2. Key priorities in order of business impact
3. Success metrics to track
4. Risk factors to monitor

Format as JSON with keys: narrative, key_priorities, success_metrics, risk_factors.
Ground all recommendations in the provided actions."""

            logger.debug("Calling Claude API for strategic recommendation")
            message = self.client.messages.create(
                model=self.model,
                max_tokens=1200,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            response_text = message.content[0].text

            try:
                result = json.loads(response_text)
                logger.info("✓ Strategic recommendation generated successfully")
            except json.JSONDecodeError:
                logger.warning("Claude response was not valid JSON, using fallback structure")
                result = {
                    'narrative': response_text,
                    'key_priorities': [],
                    'success_metrics': [],
                    'risk_factors': [],
                }

            return result
        except ValueError as e:
            logger.error(f"Validation error in strategic_recommendation: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Failed to generate strategic recommendation: {str(e)}")
            raise


def create_claude_service(api_key: str = None) -> ClaudeService:
    """Factory function to create Claude service."""
    return ClaudeService(api_key)


if __name__ == "__main__":
    # Test Claude service
    service = ClaudeService()
    
    # Simple test data
    test_summary = {
        'total_articles': 60,
        'overall_statistics': {
            'views': {'mean': 15000, 'median': 12000},
            'engagement_rate': {'mean': 0.085, 'median': 0.08},
        },
        'topic_segments': {
            'AI': {'count': 10, 'stats': {}},
            'SEO': {'count': 10, 'stats': {}},
        },
        'format_segments': {
            'Tutorial': {'count': 20, 'stats': {}},
            'Opinion': {'count': 8, 'stats': {}},
        },
        'audience_segments': {
            'Beginner': {'count': 15, 'stats': {}},
            'Enterprise': {'count': 12, 'stats': {}},
        },
        'top_performers_count': 5,
        'bottom_performers_count': 5,
        'hidden_gems_count': 4,
        'declining_content_count': 8,
        'emerging_topics': ['AI', 'Data Science'],
        'search_opportunities_count': 6,
        'content_gaps_count': 10,
    }
    
    print("Testing Claude reasoning...")
    result = service.reasoning_over_analysis(test_summary)
    print("Result:", json.dumps(result, indent=2))
