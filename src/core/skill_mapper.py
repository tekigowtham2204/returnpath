"""
ReturnPath — Skill Mapper Module

Core logic for skill-gap engine for women re-entering the workforce.
"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from enum import Enum
import json


# ============================================================
# Data Models
# ============================================================
class AnalysisLevel(Enum):
    """Severity/quality levels for analysis output."""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


@dataclass
class AnalysisResult:
    """Single analysis finding."""
    dimension: str
    score: float
    level: AnalysisLevel
    finding: str
    recommendation: str
    evidence: str = ""


@dataclass
class AnalysisReport:
    """Complete analysis report."""
    results: List[AnalysisResult] = field(default_factory=list)
    overall_score: float = 0.0
    summary: str = ""
    input_text: str = ""

    @property
    def grade(self) -> str:
        if self.overall_score >= 0.9:
            return "A"
        elif self.overall_score >= 0.8:
            return "B"
        elif self.overall_score >= 0.7:
            return "C"
        elif self.overall_score >= 0.6:
            return "D"
        return "F"


# ============================================================
# SkillMapper Engine
# ============================================================
class SkillMapper:
    """
    Core engine for skill-gap engine for women re-entering the workforce.
    
    Analyzes input against defined dimensions and produces
    structured, actionable feedback.
    """

    def __init__(self, llm_client=None):
        self.llm_client = llm_client
        self.dimensions = self._load_dimensions()

    def _load_dimensions(self) -> List[Dict[str, Any]]:
        """Load analysis dimensions for this tool."""
        return [
            {"name": "Clarity", "weight": 0.2, "description": "Is the input clear and specific?"},
            {"name": "Completeness", "weight": 0.2, "description": "Are all key elements present?"},
            {"name": "Actionability", "weight": 0.2, "description": "Can someone act on this?"},
            {"name": "Specificity", "weight": 0.2, "description": "Are details concrete, not vague?"},
            {"name": "Quality", "weight": 0.2, "description": "Overall quality assessment"},
        ]

    def analyze(self, input_text: str) -> AnalysisReport:
        """
        Run full analysis on input text.
        
        Args:
            input_text: The content to analyze
            
        Returns:
            AnalysisReport with dimension scores and recommendations
        """
        results = []
        for dim in self.dimensions:
            result = self._evaluate_dimension(input_text, dim)
            results.append(result)

        overall = sum(r.score * d["weight"] for r, d in zip(results, self.dimensions))
        
        report = AnalysisReport(
            results=results,
            overall_score=overall,
            summary=self._generate_summary(results, overall),
            input_text=input_text,
        )
        return report

    def _evaluate_dimension(self, text: str, dimension: Dict) -> AnalysisResult:
        """Evaluate input against a single dimension."""
        if self.llm_client:
            prompt = f"""Evaluate the following text on the dimension of {dimension["name"]}: 
            {dimension["description"]}
            
            Text: {text}
            
            Score from 0.0 to 1.0 and provide specific feedback."""
            
            response = self.llm_client.generate(prompt)
            score = 0.75  # Default; parse from response in production
            finding = response.content
        else:
            score = 0.75
            finding = f"[Demo] {dimension['name']} analysis: The input shows adequate quality with room for improvement."

        level = (
            AnalysisLevel.HIGH if score >= 0.8
            else AnalysisLevel.MEDIUM if score >= 0.6
            else AnalysisLevel.LOW
        )

        return AnalysisResult(
            dimension=dimension["name"],
            score=score,
            level=level,
            finding=finding,
            recommendation=f"Focus on improving {dimension['name'].lower()} for a stronger output.",
        )

    def _generate_summary(self, results: List[AnalysisResult], overall: float) -> str:
        """Generate a human-readable summary."""
        weak = [r for r in results if r.score < 0.7]
        strong = [r for r in results if r.score >= 0.8]
        
        summary = f"Overall score: {overall:.0%}. "
        if strong:
            summary += f"Strong in: {', '.join(r.dimension for r in strong)}. "
        if weak:
            summary += f"Needs work: {', '.join(r.dimension for r in weak)}."
        return summary
