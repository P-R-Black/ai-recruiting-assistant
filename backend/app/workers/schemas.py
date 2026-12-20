
from pydantic import BaseModel, ConfigDict, Field

from app.jobs.classifiers.role import JobRoleType, ResumeRecommendation


class JobAnalysisRequest(BaseModel):
    """Input data supplied to the job analysis worker."""

    title: str
    company: str

    description: str | None = None
    responsibilities: list[str] = Field(default_factory=list)
    required_qualifications: list[str] = Field(default_factory=list)
    preferred_qualifications: list[str] = Field(default_factory=list)

    resumes: dict[ResumeRecommendation, str]

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )


class JobAnalysisResult(BaseModel):
    is_relevant: bool
    role_type: JobRoleType
    recommended_resume: ResumeRecommendation

    matching_qualifications: list[str] = Field(default_factory=list)
    missing_qualifications: list[str] = Field(default_factory=list)
    relevant_experience: list[str] = Field(default_factory=list)

    reasoning: str

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )