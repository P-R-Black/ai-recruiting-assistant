
from app.jobs.classifiers.role import ResumeRecommendation
from app.resumes.loader import load_resumes
from app.workers.providers.base import BaseAIProvider
from app.workers.schemas import JobAnalysisRequest, JobAnalysisResult


class JobAnalysisWorker:
    """Coordinates job analysis through an injected AI provider."""

    def __init__(self, provider: BaseAIProvider) -> None:
        self.provider = provider
        self.resumes = load_resumes()

    def build_request(
        self,
        *,
        title: str,
        company: str,
        description: str | None = None,
        responsibilities: list[str] | None = None,
        required_qualifications: list[str] | None = None,
        preferred_qualifications: list[str] | None = None,
    ) -> JobAnalysisRequest:
        return JobAnalysisRequest(
            title=title,
            company=company,
            description=description,
            responsibilities=responsibilities or [],
            required_qualifications=required_qualifications or [],
            preferred_qualifications=preferred_qualifications or [],
            resumes=self.resumes,
        )


    def analyze_job(
        self,
        request: JobAnalysisRequest,
    ) -> JobAnalysisResult:

        result = self.provider.analyze_job(request)
        if (
            result.recommended_resume != ResumeRecommendation.UNKNOWN
            and result.recommended_resume not in request.resumes
        ):  
            raise ValueError(
                f"AI recommended a resume that was not supplied: "
                f"{result.recommended_resume.value}"
            )
        
        return result
