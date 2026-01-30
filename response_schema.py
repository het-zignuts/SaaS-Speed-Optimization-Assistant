from pydantic import BaseModel
from enum_file import Complexity
from typing import List

class Recommendation(BaseModel):
    title: str
    requirement: str
    complexity: Complexity
    expected_performance_impact: int
    additional_developer_notes: List[str]

class PerformanceAnalysisResponse(BaseModel):
    recommendations: List[Recommendation]