from app.workers.schemas import JobAnalysisRequest, JobAnalysisResult
from app.jobs.classifiers.role import JobRoleType, ResumeRecommendation



def test_worker_schema():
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

    result = JobAnalysisResult(
        is_relevant=True,
        role_type=JobRoleType.FULL_STACK,
        recommended_resume=ResumeRecommendation.FULL_STACK,
        reasoning="The experience aligns with the job requirements.",
    )
