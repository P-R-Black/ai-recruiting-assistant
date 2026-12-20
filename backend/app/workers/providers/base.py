
from abc import ABC, abstractmethod

from app.workers.schemas import (
    JobAnalysisRequest,
    JobAnalysisResult,
)


class BaseAIProvider(ABC):
    """Abstract interface for AI providers."""

    @abstractmethod
    def analyze_job(
        self,
        request: JobAnalysisRequest,
    ) -> JobAnalysisResult:
        """Analyze a job against a candidate's resume."""
        raise NotImplementedError
