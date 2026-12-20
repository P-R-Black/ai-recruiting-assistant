
from pathlib import Path

import pymupdf

from app.jobs.classifiers.role import ResumeRecommendation

RESUMES_DIR = Path(__file__).parent


RESUME_FILES = {
    ResumeRecommendation.FRONTEND: "frontend.pdf",
    ResumeRecommendation.BACKEND: "backend.pdf",
    ResumeRecommendation.FULL_STACK: "full_stack.pdf",
    ResumeRecommendation.NON_SOFTWARE: "general.pdf",
}


def load_resumes() -> dict[ResumeRecommendation, str]:
    resumes = {}

    for category, filename in RESUME_FILES.items():
        file_path = RESUMES_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Resume file not found: {file_path}"
            )

        with pymupdf.open(file_path) as document:
            resume_text = "\n".join(
                page.get_text() for page in document
            ).strip()

        if not resume_text:
            raise ValueError(
                f"No text could be extracted from resume: {filename}"
            )

        resumes[category] = resume_text

    return resumes
