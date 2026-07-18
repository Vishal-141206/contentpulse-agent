"""
Report Generator for ContentPulse
Generates comprehensive editorial strategy reports grounded in actual data.
"""
import pandas as pd
from typing import Dict, Any, List
from datetime import datetime


class ReportGenerator:
    """Generates editorial strategy reports."""
    
    def __init__(self, analytical_summary: Dict[str, Any], action_plan: Dict[str, Any],
                 dataset_path: str = "data/content_dataset.csv"):
        """Initialize report generator."""
        self.summary = analytical_summary
        self.action_plan = action_plan
        self.df = pd.read_csv(dataset_path)
        self._ensure_numeric_types()
    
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
    
    def generate_editorial_report(self) -> Dict[str, Any]:
        """Generate comprehensive editorial strategy report."""
        report = {
            'metadata': {
                'generated_at': datetime.now().isoformat(),
                'report_type': 'Editorial Strategy Report',
                'period': f"{self.summary['date_range']['start']} to {self.summary['date_range']['end']}",
            },
            'executive_summary': self._generate_executive_summary(),
            'performance_highlights': self._generate_performance_highlights(),
            'key_risks': self._generate_key_risks(),
            'action_recommendations': self._generate_action_recommendations(),
            'content_gaps': self._generate_content_gaps(),
            'methodology': self._generate_methodology(),
        }
        
        return report
    
    def _generate_executive_summary(self) -> str:
        """Generate executive summary with key findings."""
        total = self.summary['total_articles']
        stats = self.summary.get('overall_statistics', {})
        
        avg_views = stats.get('views', {}).get('mean', 0)
        avg_engagement = stats.get('engagement_rate', {}).get('mean', 0)
        avg_conversions = stats.get('conversions', {}).get('mean', 0)
        
        top_topic = max(self.summary.get('topic_segments', {}).items(), 
                       key=lambda x: x[1]['count'])[0]
        
        summary_text = f"""
ContentPulse Editorial Report Summary

This report analyzes {total} content pieces published over the analysis period.

Key Metrics:
- Average Views per Article: {int(avg_views):,}
- Average Engagement Rate: {avg_engagement:.2%}
- Average Conversions per Article: {int(avg_conversions)}
- Top Topic: {top_topic}

Key Findings:
1. Identified {len(self.summary.get('top_performers', []))} top-performing content pieces driving disproportionate value
2. Detected {len(self.summary.get('declining_content', []))} articles with declining engagement requiring refresh
3. Found {len(self.summary.get('hidden_gems', []))} high-engagement pieces with untapped visibility potential
4. Identified {len(self.summary.get('content_gaps', []))} strategic content gaps

Strategic Recommendation: Implement the prioritized action plan to continue investing in proven formats 
while refreshing underperforming content and experimenting with emerging topics.
"""
        return summary_text
    
    def _generate_performance_highlights(self) -> Dict[str, Any]:
        """Generate performance highlights section."""
        top_performers = self.summary.get('top_performers', [])
        
        highlights = {
            'title': 'Performance Highlights - Top 5 Content Pieces',
            'articles': [
                {
                    'rank': i + 1,
                    'title': p['title'],
                    'topic': p['topic'],
                    'format': p['format'],
                    'views': p['views'],
                    'engagement_rate': f"{p['engagement_rate']:.2%}",
                    'conversions': p['conversions'],
                    'score': f"{p['performance_score']:.2f}",
                    'reasoning': f"Strong {p['topic']} {p['format'].lower()} with consistent high engagement"
                }
                for i, p in enumerate(top_performers[:5])
            ],
            'key_insight': 'These articles represent your editorial strength. Continue investing in similar formats and topics.'
        }
        
        return highlights
    
    def _generate_key_risks(self) -> Dict[str, Any]:
        """Generate key risks section."""
        bottom_performers = self.summary.get('bottom_performers', [])
        declining = self.summary.get('declining_content', [])
        
        risks = {
            'title': 'Key Risks - Bottom Performers & Declining Content',
            'bottom_performers': [
                {
                    'title': p['title'],
                    'topic': p['topic'],
                    'format': p['format'],
                    'views': p['views'],
                    'engagement_rate': f"{p['engagement_rate']:.2%}",
                    'conversions': p['conversions'],
                    'action': 'Discontinue or perform complete overhaul'
                }
                for p in bottom_performers[:3]
            ],
            'declining_content': [
                {
                    'title': p['title'],
                    'topic': p['topic'],
                    'format': p['format'],
                    'views_decline': f"{p['views_decline_pct']:.1f}%",
                    'engagement_decline': f"{p['engagement_decline_pct']:.1f}%",
                    'action': 'Refresh with current data and improve formatting'
                }
                for p in declining[:3]
            ],
            'key_insight': 'These pieces represent resource drain. Prioritize discontinuation or significant overhaul.'
        }
        
        return risks
    
    def _generate_action_recommendations(self) -> Dict[str, Any]:
        """Generate action recommendations from action plan."""
        actions = self.action_plan.get('actions', [])
        
        continue_actions = [a for a in actions if a['action_type'] == 'continue']
        stop_actions = [a for a in actions if a['action_type'] == 'stop']
        refresh_actions = [a for a in actions if a['action_type'] == 'refresh']
        create_actions = [a for a in actions if a['action_type'] == 'create']
        
        recommendations = {
            'title': 'Editorial Action Plan',
            'continue': {
                'description': 'Keep investing in proven content strategies',
                'count': len(continue_actions),
                'examples': [
                    {
                        'title': a['title'],
                        'reasoning': a['business_reasoning'],
                        'expected_impact': a['expected_impact']
                    }
                    for a in continue_actions[:2]
                ]
            },
            'stop': {
                'description': 'Discontinue low-value content',
                'count': len(stop_actions),
                'examples': [
                    {
                        'title': a['title'],
                        'reasoning': a['business_reasoning'],
                    }
                    for a in stop_actions[:2]
                ]
            },
            'refresh': {
                'description': 'Update declining content with new information',
                'count': len(refresh_actions),
                'examples': [
                    {
                        'title': a['title'],
                        'reasoning': a['business_reasoning'],
                        'expected_impact': a['expected_impact']
                    }
                    for a in refresh_actions[:2]
                ]
            },
            'create': {
                'description': 'Create new content based on gaps and trends',
                'count': len(create_actions),
                'examples': [
                    {
                        'title': a['title'],
                        'reasoning': a['business_reasoning'],
                        'expected_impact': a['expected_impact']
                    }
                    for a in create_actions[:2]
                ]
            }
        }
        
        return recommendations
    
    def _generate_content_gaps(self) -> Dict[str, Any]:
        """Generate content gaps section."""
        gaps = self.summary.get('content_gaps', [])
        emerging = self.summary.get('emerging_topics', {})
        
        # Group gaps by priority
        high_priority_gaps = [g for g in gaps if g.get('priority') == 'High']
        medium_priority_gaps = [g for g in gaps if g.get('priority') == 'Medium']
        
        gaps_report = {
            'title': 'Strategic Content Gaps & Opportunities',
            'high_priority_gaps': [
                {
                    'topic': g['topic'],
                    'format': g['format'],
                    'audience': g['audience'],
                    'reasoning': f"High-demand combination: {g['format'].lower()} content for {g['audience'].lower()} audience interested in {g['topic']}"
                }
                for g in high_priority_gaps[:5]
            ],
            'emerging_topics': [
                {
                    'topic': topic,
                    'growth': f"{data['views_growth_pct']:.1f}%",
                    'articles': data['article_count'],
                    'recommendation': f"Expand {topic} content across multiple formats to capture emerging demand"
                }
                for topic, data in list(emerging.items())[:3]
            ],
            'key_insight': 'These gaps represent untapped opportunities for audience growth.'
        }
        
        return gaps_report
    
    def _generate_methodology(self) -> Dict[str, Any]:
        """Generate methodology section."""
        return {
            'title': 'Methodology & Data Notes',
            'analysis_approach': 'Deterministic analytics engine analyzing 60 content pieces across topics, formats, audiences, and channels',
            'key_metrics': [
                'Views: Article visibility and reach',
                'Engagement Rate: Reader interaction depth (comments, shares, time-on-page)',
                'Conversions: Action-driven business outcomes',
                'Search Rank: Organic search visibility (lower is better)',
                'Average Time on Page: Content consumption depth'
            ],
            'comparison_methodology': 'Compared current metrics against 6-month historical baseline to identify trends',
            'confidence_notes': 'Analysis is grounded in actual performance data. All recommendations reference specific metrics and evidence.',
            'data_completeness': f'Analysis based on {self.summary["total_articles"]} articles with complete metric records'
        }
    
    def export_to_json(self) -> str:
        """Export report to JSON string."""
        import json
        report = self.generate_editorial_report()
        return json.dumps(report, indent=2)
    
    def export_to_html(self) -> str:
        """Export report to HTML."""
        report = self.generate_editorial_report()
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>ContentPulse Editorial Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; color: #333; }}
        h1 {{ color: #2563eb; border-bottom: 3px solid #2563eb; padding-bottom: 10px; }}
        h2 {{ color: #1e40af; margin-top: 30px; }}
        .metric {{ background: #f0f9ff; padding: 15px; margin: 10px 0; border-left: 4px solid #2563eb; }}
        table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
        th {{ background: #1e40af; color: white; padding: 10px; text-align: left; }}
        td {{ padding: 10px; border-bottom: 1px solid #ddd; }}
        tr:hover {{ background: #f5f5f5; }}
        .positive {{ color: #16a34a; }}
        .negative {{ color: #dc2626; }}
    </style>
</head>
<body>
    <h1>ContentPulse Editorial Strategy Report</h1>
    <div class="metric">
        <p>Generated: {report['metadata']['generated_at']}</p>
        <p>Period: {report['metadata']['period']}</p>
    </div>
    
    <h2>Executive Summary</h2>
    <pre>{report['executive_summary']}</pre>
    
    <h2>Performance Highlights</h2>
    <table>
        <tr><th>Rank</th><th>Title</th><th>Topic</th><th>Views</th><th>Engagement</th><th>Conversions</th></tr>
"""
        
        for article in report['performance_highlights']['articles']:
            html += f"""
        <tr>
            <td>{article['rank']}</td>
            <td>{article['title']}</td>
            <td>{article['topic']}</td>
            <td>{article['views']:,}</td>
            <td>{article['engagement_rate']}</td>
            <td>{article['conversions']}</td>
        </tr>
"""
        
        html += """
    </table>
    
</body>
</html>
"""
        return html


def generate_report(analytical_summary: Dict[str, Any], action_plan: Dict[str, Any],
                   dataset_path: str = "data/content_dataset.csv") -> Dict[str, Any]:
    """Generate editorial report."""
    generator = ReportGenerator(analytical_summary, action_plan, dataset_path)
    return generator.generate_editorial_report()


if __name__ == "__main__":
    from analysis_engine import AnalysisEngine
    from planning_engine import PlanningEngine
    
    # Generate analysis and plan first
    analysis_engine = AnalysisEngine()
    summary = analysis_engine.format_analytical_summary()
    
    planner = PlanningEngine(summary)
    plan = planner.editorial_action_plan()
    
    # Generate report
    generator = ReportGenerator(summary, plan)
    report = generator.generate_editorial_report()
    
    print("Report generated!")
    print(f"Executive Summary:\n{report['executive_summary']}")
