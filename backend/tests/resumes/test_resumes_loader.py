
from app.jobs.classifiers.role import ResumeRecommendation
from app.resumes.loader import load_resumes


def test_load_resumes():
    resumes = load_resumes()

    assert set(resumes.keys()) == {
        ResumeRecommendation.FRONTEND,
        ResumeRecommendation.BACKEND,
        ResumeRecommendation.FULL_STACK,
        ResumeRecommendation.NON_SOFTWARE,
    }

    for category, resume_text in resumes.items():
        assert isinstance(resume_text, str)
        assert resume_text.strip(), f"{category} resume is empty"
