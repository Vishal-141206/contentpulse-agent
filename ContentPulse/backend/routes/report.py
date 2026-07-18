"""
Report route - Generate comprehensive editorial strategy report
"""
from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from datetime import datetime

from backend.services.analysis_engine import AnalysisEngine
from backend.services.planning_engine import PlanningEngine
from backend.services.report_generator import ReportGenerator
from backend.utils.helpers import log_request, log_error

router = APIRouter(prefix="/report", tags=["report"])


@router.post("")
async def generate_report() -> Dict[str, Any]:
    """
    Generate comprehensive editorial strategy report:
    - Executive summary
    - Performance highlights (top 5)
    - Key risks (bottom 5 + declining trends)
    - Action plan (Continue, Stop, Refresh, Improve, Experiment, Create)
    - Content gaps and opportunities
    - Methodology notes
    
    All recommendations are grounded in actual metrics from the dataset.
    """
    log_request("/report", "POST")
    
    try:
        # Generate analysis
        analysis_engine = AnalysisEngine()
        analysis = analysis_engine.format_analytical_summary()
        
        # Generate action plan
        planner = PlanningEngine(analysis)
        action_plan = planner.editorial_action_plan()
        
        # Generate report
        generator = ReportGenerator(analysis, action_plan)
        report = generator.generate_editorial_report()
        
        return {
            'timestamp': datetime.now().isoformat(),
            'report': report,
        }
    
    except Exception as e:
        log_error("/report", e)
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.post("/export/json")
async def export_report_json() -> Dict[str, Any]:
    """Export report as JSON."""
    log_request("/report/export/json", "POST")
    
    try:
        analysis_engine = AnalysisEngine()
        analysis = analysis_engine.format_analytical_summary()
        
        planner = PlanningEngine(analysis)
        action_plan = planner.editorial_action_plan()
        
        generator = ReportGenerator(analysis, action_plan)
        report = generator.generate_editorial_report()
        
        return {
            'format': 'json',
            'timestamp': datetime.now().isoformat(),
            'report': report,
        }
    
    except Exception as e:
        log_error("/report/export/json", e)
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.post("/export/html")
async def export_report_html() -> Dict[str, Any]:
    """Export report as HTML."""
    log_request("/report/export/html", "POST")
    
    try:
        analysis_engine = AnalysisEngine()
        analysis = analysis_engine.format_analytical_summary()
        
        planner = PlanningEngine(analysis)
        action_plan = planner.editorial_action_plan()
        
        generator = ReportGenerator(analysis, action_plan)
        html = generator.export_to_html()
        
        return {
            'format': 'html',
            'timestamp': datetime.now().isoformat(),
            'html': html,
        }
    
    except Exception as e:
        log_error("/report/export/html", e)
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
