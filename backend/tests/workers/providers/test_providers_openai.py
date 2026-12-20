
import pytest
import json
from types import SimpleNamespace

from app.workers.providers.openai import OpenAIProvider
from app.workers.schemas import JobAnalysisRequest, JobAnalysisResult
from app.jobs.classifiers.role import (
    JobRoleType,
    ResumeRecommendation,
)

from app.workers.service import JobAnalysisWorker
from app.workers.prompts import JOB_ANALYSIS_SYSTEM_PROMPT


class FakeResponses:
    def __init__(self, parsed_result):
        self.parsed_result = parsed_result
        self.kwargs = None

    def parse(self, **kwargs):
        self.kwargs = kwargs
        return SimpleNamespace(output_parsed=self.parsed_result)


class FakeOpenAIClient:
    def __init__(self, parsed_result):
        self.responses = FakeResponses(parsed_result)


def test_openai_provider_returns_parsed_job_analysis():
    expected_result = JobAnalysisResult(
        is_relevant=True,
        role_type=JobRoleType.FULL_STACK,
        recommended_resume=ResumeRecommendation.FULL_STACK,
        matching_qualifications=["React", "Python"],
        missing_qualifications=["AWS"],
        relevant_experience=["Developed full-stack applications"],
        reasoning="The candidate's experience aligns with the position.",
    )

    fake_client = FakeOpenAIClient(expected_result)

    provider = OpenAIProvider(
        client=fake_client,
        api_key="test-api-key",
        model="test-model",
    )

    request = JobAnalysisRequest(
        title="Full Stack Developer",
        company="Example Company",
        description="Develop web applications using React and Python.",
        resumes={
            ResumeRecommendation.FRONTEND: "Example frontend resume",
            ResumeRecommendation.BACKEND: "Example backend resume",
            ResumeRecommendation.FULL_STACK: "Experience developing full-stack applications.",
        },
    )

    result = provider.analyze_job(request)

    assert result == expected_result

    assert fake_client.responses.kwargs["model"] == "test-model"
    assert fake_client.responses.kwargs["text_format"] is JobAnalysisResult
    assert (
    fake_client.responses.kwargs["input"][0]["content"]
    == JOB_ANALYSIS_SYSTEM_PROMPT
    )

    user_message = fake_client.responses.kwargs["input"][1]["content"]

    user_input = json.loads(user_message)

    assert "candidate_resumes" in user_input
    assert set(user_input["candidate_resumes"].keys()) == {
        "frontend",
        "backend",
        "full_stack",
    }

    assert "resume" not in user_input["job"]
    assert "resumes" not in user_input["job"]


class FailingAIProvider:
    def analyze_job(self, request: JobAnalysisRequest) -> JobAnalysisResult:
        raise RuntimeError("AI provider unavailable")


def test_worker_propagates_provider_failure():
    worker = JobAnalysisWorker(provider=FailingAIProvider())

    request = JobAnalysisRequest(
        title="Full Stack Developer",
        company="Example Company",
        description="Develop web applications.",
        resumes={
        ResumeRecommendation.FRONTEND: "Example frontend resume",
        ResumeRecommendation.BACKEND: "Example backend resume",
        ResumeRecommendation.FULL_STACK: "Example full-stack resume",
    },
    )

    with pytest.raises(RuntimeError, match="AI provider unavailable"):
        worker.analyze_job(request)


def test_openai_provider_initialization():
    provider = OpenAIProvider(
        api_key="test-api-key",
        model="gpt-4o-mini",
    )

    worker = JobAnalysisWorker(provider=provider)

    assert worker.provider is provider
    assert provider.model == "gpt-4o-mini"