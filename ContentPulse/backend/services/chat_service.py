"""
Chat Service for ContentPulse
Implements retrieval-augmented answering for editorial Q&A.
"""
import pandas as pd
from typing import Dict, Any, List, Optional
from pathlib import Path
import json
from anthropic import Anthropic
from backend.utils.helpers import configure_logger


logger = configure_logger(__name__)


class ChatService:
    """RAG-based chat service for content analytics Q&A."""

    def __init__(self, dataset_path: str = "data/content_dataset.csv"):
        """Initialize chat service with dataset."""
        try:
            logger.debug(f"Initializing chat service with dataset: {dataset_path}")
            if not Path(dataset_path).exists():
                raise FileNotFoundError(f"Dataset not found at {dataset_path}")
            self.df = pd.read_csv(dataset_path)
            if self.df.empty:
                raise ValueError("Dataset is empty")
            self.client = Anthropic()
            self.model = "claude-3-5-sonnet-20241022"
            self._ensure_numeric_types()
            logger.info(f"✓ Chat service initialized with {len(self.df)} articles")
        except FileNotFoundError as e:
            logger.error(f"Dataset file not found: {str(e)}")
            raise
        except ValueError as e:
            logger.error(f"Invalid dataset: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Failed to initialize chat service: {str(e)}")
            raise
    
    def _ensure_numeric_types(self) -> None:
        """Convert columns to numeric types."""
        numeric_cols = [
            'views', 'engagement_rate', 'avg_time_on_page', 'conversions',
            'search_rank', 'word_count', 'duration',
            'previous_views', 'previous_engagement_rate', 'previous_avg_time_on_page',
            'previous_conversions', 'previous_search_rank'
        ]
        for col in numeric_cols:
            if col in self.df.columns:
                self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
    
    def _parse_question(self, question: str) -> Dict[str, Any]:
        """Parse question to extract intent and entities."""
        question_lower = question.lower()
        
        # Extract entities
        topics = []
        if 'ai' in question_lower:
            topics.append('AI')
        if 'seo' in question_lower:
            topics.append('SEO')
        if 'marketing' in question_lower:
            topics.append('Marketing')
        if 'product' in question_lower:
            topics.append('Product')
        if 'data science' in question_lower or 'data' in question_lower:
            topics.append('Data Science')
        if 'career' in question_lower:
            topics.append('Career')
        
        formats = []
        if 'tutorial' in question_lower:
            formats.append('Tutorial')
        if 'listicle' in question_lower or 'list' in question_lower:
            formats.append('Listicle')
        if 'opinion' in question_lower:
            formats.append('Opinion')
        if 'video' in question_lower:
            formats.append('Video')
        if 'case study' in question_lower or 'case' in question_lower:
            formats.append('Case Study')
        
        audiences = []
        if 'beginner' in question_lower:
            audiences.append('Beginner')
        if 'intermediate' in question_lower or 'advanced' in question_lower:
            audiences.append('Intermediate')
        if 'enterprise' in question_lower:
            audiences.append('Enterprise')
        
        channels = []
        if 'blog' in question_lower:
            channels.append('Blog')
        if 'linkedin' in question_lower:
            channels.append('LinkedIn')
        if 'newsletter' in question_lower:
            channels.append('Newsletter')
        if 'youtube' in question_lower:
            channels.append('YouTube')
        
        # Determine intent
        intent = 'general'
        if any(word in question_lower for word in ['top', 'best', 'performing', 'high']):
            intent = 'top_performers'
        elif any(word in question_lower for word in ['worst', 'bottom', 'low', 'poor']):
            intent = 'bottom_performers'
        elif any(word in question_lower for word in ['trend', 'growing', 'emerging', 'rise']):
            intent = 'trends'
        elif any(word in question_lower for word in ['compare', 'vs', 'difference']):
            intent = 'comparison'
        
        return {
            'question': question,
            'intent': intent,
            'topics': topics,
            'formats': formats,
            'audiences': audiences,
            'channels': channels,
        }
    
    def _search_relevant_articles(self, parsed_question: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Search for relevant articles based on parsed question."""
        result_df = self.df.copy()
        
        # Filter by topics
        if parsed_question['topics']:
            result_df = result_df[result_df['topic'].isin(parsed_question['topics'])]
        
        # Filter by formats
        if parsed_question['formats']:
            result_df = result_df[result_df['format'].isin(parsed_question['formats'])]
        
        # Filter by audiences
        if parsed_question['audiences']:
            result_df = result_df[result_df['audience_segment'].isin(parsed_question['audiences'])]
        
        # Filter by channels
        if parsed_question['channels']:
            result_df = result_df[result_df['channel'].isin(parsed_question['channels'])]
        
        # Sort by relevance (engagement rate)
        result_df = result_df.sort_values('engagement_rate', ascending=False)
        
        # Return top 5 most relevant
        return [
            {
                'id': row['id'],
                'title': row['title'],
                'topic': row['topic'],
                'format': row['format'],
                'channel': row['channel'],
                'audience': row['audience_segment'],
                'views': int(row['views']),
                'engagement_rate': float(row['engagement_rate']),
                'conversions': int(row['conversions']),
                'search_rank': int(row['search_rank']),
            }
            for _, row in result_df.head(5).iterrows()
        ]
    
    def _get_segment_stats(self, articles: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Get aggregated stats for segments."""
        if not articles:
            return {}
        
        article_ids = [a['id'] for a in articles]
        segment_df = self.df[self.df['id'].isin(article_ids)]
        
        stats = {
            'article_count': len(segment_df),
            'avg_views': int(segment_df['views'].mean()),
            'avg_engagement': float(segment_df['engagement_rate'].mean()),
            'avg_conversions': int(segment_df['conversions'].mean()),
            'avg_search_rank': int(segment_df['search_rank'].mean()),
            'total_views': int(segment_df['views'].sum()),
            'total_conversions': int(segment_df['conversions'].sum()),
        }
        
        return stats
    
    def _get_historical_trends(self, articles: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Get historical trend data for articles."""
        if not articles:
            return {}
        
        article_ids = [a['id'] for a in articles]
        segment_df = self.df[self.df['id'].isin(article_ids)]
        
        views_change = (segment_df['views'].sum() - segment_df['previous_views'].sum()) / segment_df['previous_views'].sum()
        engagement_change = (segment_df['engagement_rate'].mean() - segment_df['previous_engagement_rate'].mean()) / segment_df['previous_engagement_rate'].mean()
        
        return {
            'views_trend': 'up' if views_change > 0 else 'down',
            'views_change_pct': float(views_change * 100),
            'engagement_trend': 'up' if engagement_change > 0 else 'down',
            'engagement_change_pct': float(engagement_change * 100),
        }
    
    def _compile_evidence(self, question: str, articles: List[Dict[str, Any]], 
                          segment_stats: Dict[str, Any], trends: Dict[str, Any]) -> str:
        """Compile evidence for Claude reasoning."""
        evidence = f"""
Question: {question}

Relevant Articles Found: {len(articles)}
"""
        
        if articles:
            evidence += "\nTop Relevant Articles:\n"
            for article in articles[:3]:
                evidence += f"- {article['title']}: {article['views']} views, {article['engagement_rate']:.2%} engagement\n"
        
        if segment_stats:
            evidence += f"\nSegment Statistics:\n"
            evidence += f"- Average Views: {segment_stats.get('avg_views', 'N/A')}\n"
            evidence += f"- Average Engagement: {segment_stats.get('avg_engagement', 0):.2%}\n"
            evidence += f"- Total Conversions: {segment_stats.get('total_conversions', 0)}\n"
        
        if trends:
            evidence += f"\nHistorical Trends:\n"
            evidence += f"- Views Trend: {trends.get('views_trend', 'N/A')} ({trends.get('views_change_pct', 0):.1f}%)\n"
            evidence += f"- Engagement Trend: {trends.get('engagement_trend', 'N/A')} ({trends.get('engagement_change_pct', 0):.1f}%)\n"
        
        return evidence
    
    def _generate_grounded_answer(self, question: str, articles: List[Dict[str, Any]], 
                                   segment_stats: Dict[str, Any], trends: Dict[str, Any]) -> Dict[str, Any]:
        """Generate grounded answer without Claude using deterministic analysis."""
        logger.info("Generating grounded answer using dataset analysis (Claude unavailable)")
        
        # Build answer based on articles and stats
        answer_parts = []
        key_insights = []
        recommendations = []
        
        if articles:
            top_article = articles[0]
            answer_parts.append(f"Based on dataset analysis, the top performing content is '{top_article['title']}' "
                              f"with {top_article['views']:,} views and {top_article['engagement_rate']:.1%} engagement.")
            key_insights.append(f"Best article: {top_article['title']} ({top_article['views']:,} views)")
        
        if segment_stats:
            avg_views = segment_stats.get('avg_views', 0)
            avg_engagement = segment_stats.get('avg_engagement', 0)
            total_conversions = segment_stats.get('total_conversions', 0)
            
            answer_parts.append(f"Content segment analysis shows average views of {avg_views:,}, "
                              f"engagement rate of {avg_engagement:.1%}, and {total_conversions} total conversions.")
            key_insights.append(f"Average engagement: {avg_engagement:.1%}")
            key_insights.append(f"Total conversions: {total_conversions}")
        
        if trends:
            views_trend = trends.get('views_trend', 'stable')
            views_pct = trends.get('views_change_pct', 0)
            engagement_trend = trends.get('engagement_trend', 'stable')
            
            answer_parts.append(f"Historical trend analysis indicates views are {views_trend} by {abs(views_pct):.1f}%, "
                              f"and engagement is trending {engagement_trend}.")
            key_insights.append(f"Views trend: {views_trend} ({views_pct:+.1f}%)")
        
        if not answer_parts:
            answer_parts.append("No specific data found matching the question criteria. "
                              "Please refine your question to get more targeted results.")
        
        # Generate recommendations based on data
        if articles and articles[0]['engagement_rate'] > 0.05:
            recommendations.append("Continue producing content in the top-performing topic/format combination")
        if segment_stats and segment_stats.get('avg_engagement', 0) > 0.04:
            recommendations.append("Scale up distribution for high-engagement content segments")
        if not recommendations:
            recommendations.append("Review content strategy based on your performance metrics")

        
        return {
            'answer': ' '.join(answer_parts),
            'confidence': 0.65,  # Lower confidence for fallback
            'key_insights': key_insights,
            'recommendations': recommendations,
            'is_claude_generated': False,
        }

    def retrieval_augmented_answer(self, question: str) -> Dict[str, Any]:
        """
        Answer a question using RAG approach:
        1. Parse question
        2. Search for relevant articles
        3. Get segment stats
        4. Get historical trends
        5. Compile evidence
        6. Try Claude to explain (with fallback to grounded analysis)
        7. Return grounded answer
        """
        try:
            logger.info(f"Processing question: {question[:50]}...")

            if not question or not question.strip():
                raise ValueError("Question cannot be empty")

            # Step 1: Parse question
            logger.debug("Step 1: Parsing question")
            parsed = self._parse_question(question)

            # Step 2: Search relevant articles
            logger.debug("Step 2: Searching relevant articles")
            articles = self._search_relevant_articles(parsed)

            # Step 3: Get segment stats
            logger.debug("Step 3: Getting segment statistics")
            segment_stats = self._get_segment_stats(articles)

            # Step 4: Get historical trends
            logger.debug("Step 4: Getting historical trends")
            trends = self._get_historical_trends(articles)

            # Step 5: Compile evidence
            logger.debug("Step 5: Compiling evidence")
            evidence = self._compile_evidence(question, articles, segment_stats, trends)

            # Step 6: Try to call Claude (with fallback)
            response = None
            claude_available = True
            
            try:
                logger.debug("Step 6: Calling Claude for answer")
                prompt = f"""{evidence}

Based on the evidence above, provide a comprehensive answer to the question.
Your answer should:
1. Directly address the question
2. Reference specific metrics from the evidence
3. Provide actionable insights
4. Never add data not present in the evidence

Format response as JSON with keys: answer, confidence, key_insights, recommendations."""

                message = self.client.messages.create(
                    model=self.model,
                    max_tokens=1000,
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )

                response_text = message.content[0].text

                try:
                    response = json.loads(response_text)
                    response['is_claude_generated'] = True
                    logger.debug("Successfully parsed Claude response as JSON")
                except json.JSONDecodeError:
                    logger.warning("Claude response was not valid JSON, using fallback structure")
                    response = {
                        'answer': response_text,
                        'confidence': 0.7,
                        'key_insights': [],
                        'recommendations': [],
                        'is_claude_generated': True,
                    }
            
            except Exception as claude_error:
                logger.warning(f"Claude API failed ({type(claude_error).__name__}): {str(claude_error)[:100]}. "
                              f"Using fallback grounded analysis.")
                claude_available = False
                response = self._generate_grounded_answer(question, articles, segment_stats, trends)

            # Step 7: Return grounded answer
            result = {
                'question': question,
                'answer': response.get('answer', ''),
                'confidence': response.get('confidence', 0.65),
                'key_insights': response.get('key_insights', []),
                'recommendations': response.get('recommendations', []),
                'is_claude_generated': response.get('is_claude_generated', False),
                'evidence': {
                    'articles_found': len(articles),
                    'segment_stats': segment_stats,
                    'trends': trends,
                },
            }

            if claude_available:
                logger.info(f"✓ Question answered by Claude with confidence: {result['confidence']}")
            else:
                logger.info(f"✓ Question answered with fallback analysis (confidence: {result['confidence']})")
            
            return result
        except ValueError as e:
            logger.error(f"Validation error in retrieval_augmented_answer: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Failed to answer question using RAG: {str(e)}")
            raise


def create_chat_service(dataset_path: str = "data/content_dataset.csv") -> ChatService:
    """Factory function to create chat service."""
    return ChatService(dataset_path)


if __name__ == "__main__":
    service = ChatService()
    
    # Test questions
    test_questions = [
        "What are the best performing tutorials for AI?",
        "How is our beginner content performing?",
        "What are emerging topics with growth?",
    ]
    
    for q in test_questions:
        print(f"\nQuestion: {q}")
        result = service.retrieval_augmented_answer(q)
        print(f"Answer: {result['answer'][:200]}...")
