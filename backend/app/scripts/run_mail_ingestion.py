import logging

from app.core.config import settings
from app.core.database import SessionLocal
from app.orchestrator.orchestrator import run_mail_ingestion
from app.workers.providers.openai import OpenAIProvider
from app.workers.service import JobAnalysisWorker

logger = logging.getLogger(__name__)


def main():
    
    if not settings.openai_api_key:
        raise ValueError("OPENAI_API_KEY is not configured.")

    db = SessionLocal()
    
    provider = OpenAIProvider(
        api_key=settings.openai_api_key,
        model=settings.openai_model,
        )

    worker = JobAnalysisWorker(provider=provider)

    try:
        run_mail_ingestion(
            db=db,
            outlook_application_id=settings.application_id,
            outlook_client_secret=settings.client_secret,
            icloud_username=settings.icloud_username,
            icloud_password=settings.icloud_password,
            worker=worker
        )
    finally:
        db.close()


if __name__ == "__main__":
    main()


# /Users/paulblack/VS Code/ai-recruiting-assistant/backend/app/scripts/run_mail_ingestion.py