
import json

from openai import OpenAI

from app.workers.prompts import JOB_ANALYSIS_SYSTEM_PROMPT
from app.workers.providers.base import BaseAIProvider
from app.workers.schemas import JobAnalysisRequest, JobAnalysisResult


class OpenAIProvider(BaseAIProvider):
    """OpenAI implementation of the AI provider interface."""

    def __init__(
        self,
        api_key: str,
        model: str = "gpt-4o-mini",
        client: OpenAI | None = None,
    ) -> None:
        self.client = client or OpenAI(api_key=api_key)
        self.model = model
        
    def analyze_job(
        self,
        request: JobAnalysisRequest,
    ) -> JobAnalysisResult:
    

        user_input = {
            "job": request.model_dump(
                mode="json",
                exclude={"resumes"},
            ),
            "candidate_resumes": {
                category.value:resume_text 
                for category, resume_text in request.resumes.items()
            }
        }

        response = self.client.responses.parse(
            model=self.model,
            input=[
                {
                    "role": "system",
                    "content": JOB_ANALYSIS_SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": json.dumps(user_input, indent=2),
                },
            ],
            text_format=JobAnalysisResult,
        )

        result = response.output_parsed

        if result is None:
            raise RuntimeError(
                "OpenAI did not return a valid job analysis result."
            )

        return result
