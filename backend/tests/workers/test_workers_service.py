import pytest
from app.workers.service import JobAnalysisWorker
from app.workers.schemas import JobAnalysisRequest, JobAnalysisResult
from app.jobs.classifiers.role import (
    JobRoleType,
    ResumeRecommendation,
)
from app.workers import service


class FakeAIProvider:
    def __init__(self, result: JobAnalysisResult):
        self.result = result
        self.received_request = None

    def analyze_job(self, request: JobAnalysisRequest) -> JobAnalysisResult:
        self.received_request = request
        return self.result


def test_worker_builds_analysis_request(monkeypatch):
    expected_resumes = {
        ResumeRecommendation.FRONTEND: "Frontend resume text",
        ResumeRecommendation.BACKEND: "Backend resume text",
        ResumeRecommendation.FULL_STACK: "Full-stack resume text",
        ResumeRecommendation.NON_SOFTWARE: "General resume text",
    }

    def fake_load_resumes():
        return expected_resumes

    monkeypatch.setattr(
        service,
        "load_resumes",
        fake_load_resumes,
    )

    provider = FakeAIProvider(result=None)
    worker = JobAnalysisWorker(provider=provider)

    request = worker.build_request(
        title="Backend Developer",
        company="Example Company",
        description="Develop and maintain REST APIs.",
        responsibilities=["Build backend services"],
        required_qualifications=["Python", "Django"],
        preferred_qualifications=["Docker"],
    )

    assert request.title == "Backend Developer"
    assert request.company == "Example Company"
    assert request.description == "Develop and maintain REST APIs."
    assert request.responsibilities == ["Build backend services"]
    assert request.required_qualifications == ["Python", "Django"]
    assert request.preferred_qualifications == ["Docker"]
    assert request.resumes == expected_resumes


def test_worker_builds_request_with_default_empty_lists(monkeypatch):
    expected_resumes = {
        ResumeRecommendation.FRONTEND: "Frontend resume text",
        ResumeRecommendation.BACKEND: "Backend resume text",
        ResumeRecommendation.FULL_STACK: "Full-stack resume text",
        ResumeRecommendation.NON_SOFTWARE: "General resume text",
    }

    monkeypatch.setattr(
        service,
        "load_resumes",
        lambda: expected_resumes,
    )

    worker = JobAnalysisWorker(provider=FakeAIProvider(result=None))

    request = worker.build_request(
        title="Software Developer",
        company="Example Company",
    )

    assert request.responsibilities == []
    assert request.required_qualifications == []
    assert request.preferred_qualifications == []


def test_worer_builds_request_without_description(monkeypatch):
    expected_resumes = {
        ResumeRecommendation.FRONTEND: "Frontend resume text",
        ResumeRecommendation.BACKEND: "Backend resume text",
        ResumeRecommendation.FULL_STACK: "Full-stack resume text",
        ResumeRecommendation.NON_SOFTWARE: "General resume text",
    }

    monkeypatch.setattr(
        service,
        "load_resumes",
        lambda: expected_resumes,
    )

    worker = JobAnalysisWorker(provider=FakeAIProvider(result=None))

    request = worker.build_request(
        title="Software Developer",
        company="Example Company",
    )

    assert request.description is None


def test_analyze_job_accepts_unknown_resume_recommendation():
    request = JobAnalysisRequest(
        title="Software Developer",
        company="Example Company",
        description="Develop software applications.",
        resumes={
            ResumeRecommendation.FRONTEND: "Frontend resume content",
            ResumeRecommendation.BACKEND: "Backend resume content",
        },
    )

    expected_result = JobAnalysisResult(
        is_relevant=True,
        role_type=JobRoleType.UNKNOWN,
        recommended_resume=ResumeRecommendation.UNKNOWN,
        reasoning="There is insufficient information to recommend a resume.",
    )

    provider = FakeAIProvider(result=expected_result)
    worker = JobAnalysisWorker(provider=provider)

    result = worker.analyze_job(request)

    assert result == expected_result
    assert result.recommended_resume == ResumeRecommendation.UNKNOWN


def test_analyze_job_rejects_unavailable_resume_recommendation():
    request = JobAnalysisRequest(
        title="Frontend Developer",
        company="Example Company",
        description="Develop frontend applications.",
        resumes={
            ResumeRecommendation.FRONTEND: "Frontend resume content",
            ResumeRecommendation.BACKEND: "Backend resume content",
        },
    )

    provider_result = JobAnalysisResult(
        is_relevant=True,
        role_type=JobRoleType.FRONTEND,
        recommended_resume=ResumeRecommendation.FULL_STACK,
        reasoning="The candidate's full-stack experience is a strong match.",
    )

    provider = FakeAIProvider(result=provider_result)
    worker = JobAnalysisWorker(provider=provider)

    with pytest.raises(
        ValueError,
        match="AI recommended a resume that was not supplied",
    ):
        worker.analyze_job(request)


def test_analyze_job_delegates_to_provider():
    request = JobAnalysisRequest(
        title="Frontend Developer",
        company="Example Company",
        description="Develop frontend applications.",
        resumes={
            ResumeRecommendation.FRONTEND: "Frontend resume content",
            ResumeRecommendation.BACKEND: "Backend resume content",
        },
    )

    expected_result = JobAnalysisResult(
        is_relevant=True,
        role_type=JobRoleType.FRONTEND,
        recommended_resume=ResumeRecommendation.FRONTEND,
        matching_qualifications=["React", "TypeScript"],
        missing_qualifications=["GraphQL"],
        relevant_experience=["Built React applications."],
        reasoning="The candidate's frontend experience aligns with the position.",
    )

    provider = FakeAIProvider(result=expected_result)
    worker = JobAnalysisWorker(provider=provider)

    result = worker.analyze_job(request)

    assert provider.received_request is request
    assert result is expected_result


