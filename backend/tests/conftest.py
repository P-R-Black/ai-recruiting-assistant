from datetime import UTC, datetime, timezone
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.jobs.models import Job
from app.jobs.schemas import JobCreate

from app.mail.models import Email
from app.mail.models import EmailProvider, EmploymentType, WorkLocation
from app.mail.schemas import EmailCreate

from app.jobs.classifiers.role import JobRoleType, ResumeRecommendation

from app.main import app
from app.mail.mail_services.service import SalaryPeriod


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def job_data() -> JobCreate:
    fingerprint = "a" * 64
    return JobCreate(
        title="Senior Python Developer",
        company="OpenAI",
        location="Remote",
        employment_type=EmploymentType.FULL_TIME,
        work_location=WorkLocation.REMOTE,
        salary_min=150000,
        salary_max=200000,
        salary_currency="USD",
        salary_period=SalaryPeriod.HOURLY,
        description="A long enough description for validation purposes.",
        job_url="https://example.com/jobs/1",
        source="mail",
        fingerprint=fingerprint
     
    )

@pytest.fixture
def job_payload():
    fingerprint = "a" * 64
    return {
        "title": "Senior Python Developer",
        "company": "OpenAI",
        "location": "Remote",
        "employment_type": EmploymentType.FULL_TIME.value,
        "work_location": WorkLocation.REMOTE.value,
        "salary_min": 150000,
        "salary_max": 200000,
        "salary_currency": "USD",
        "description": "A long enough description for validation purposes.",
        "job_url": "https://example.com/jobs/1",
        "source": "mail",
        "fingerprint": fingerprint,
        # "role_type": JobRoleType.UNKNOWN,
        # "recommended_resume": ResumeRecommendation.UNKNOWN,
        # "is_relevant": False
    }

@pytest.fixture
def job_payload_two():
    fingerprint = "b" * 64
    return {
        "title": "UI/UX Designer",
        "company": "UI Major Designs",
        "location": "Remote",
        "employment_type": EmploymentType.FULL_TIME.value,
        "work_location": WorkLocation.REMOTE.value,
        "salary_min": 150000,
        "salary_max": 200000,
        "salary_currency": "USD",
        "description": "Talented UI/UX developer needed for big project.",
        "job_url": "https://example.com/jobs/2",
        "source": "mail",
        "fingerprint": fingerprint,
        "role_type": JobRoleType.NON_SOFTWARE,
        "recommended_resume": ResumeRecommendation.NON_SOFTWARE,
        "is_relevant": False
    }

@pytest.fixture
def db() -> Session:
    session = SessionLocal()

    session.query(Job).delete()
    session.query(Email).delete()
    session.commit()

    try:
        yield session
    finally:
        session.rollback()
        session.query(Job).delete()
        session.query(Email).delete()
        session.commit()
        session.close()
        
# @pytest.fixture
# def db() -> Session:
#     session = SessionLocal()

#     session.query(Job).delete()
#     session.query(Email).delete()
#     session.commit()

#     try:
#         yield session
#     finally:
#         session.rollback()
#         session.query(Job).delete()
#         session.query(Email).delete()
#         session.commit()
#         session.close()




@pytest.fixture
def email_data():
    return EmailCreate(
        provider=EmailProvider.APPLE,
        message_id="<message-1@example.com>",
        subject="Python Developer",
        sender="jobs@example.com",
        recipient="me@example.com",
        received_at=datetime.now(UTC),
        raw_body="This is a sample job email"
    )



def sample_job_email_complete() -> EmailCreate:
    return EmailCreate(
        provider=EmailProvider.APPLE,
        message_id="<123@example.com>",
        subject="Junior Frontend Developer",
        sender="Talent Team <talent@google.com>",
        recipient="paul@example.com",
        received_at=datetime.now(timezone.utc),
        raw_body="""
            Junior Frontend Developer

            OpenAI

            Orlando, FL

            Salary: $180,000 - $220,000

            Remote

            Apply here:
            https://jobs.openai.com/12345

            Jane Smith
            
            Senior Recruiter

            OpenAI
            """,
                )

def sample_job_email_multi_emails() -> EmailCreate:
    return EmailCreate(
        provider=EmailProvider.APPLE,
        message_id="<123@example.com>",
        subject="Junior Frontend Developer",
        sender="Talent Team <talent@google.com>",
        recipient="paul@example.com",
        received_at=datetime.now(timezone.utc),
        raw_body="""
            Junior Frontend Developer

            OpenAI

            Orlando, FL

            Salary: $180,000 - $220,000

            Remote

            View in browswer:
            https://email.linkedin.com/12345

            Apply here:
            https://careers.google.com/12345

            Jane Smith
            
            Senior Recruiter

            OpenAI

            Unsubscribe here:
            https://email.linkedin.com/unsubscribe
            
            """,
                )

def sample_job_email_no_emails() -> EmailCreate:
    return EmailCreate(
        provider=EmailProvider.APPLE,
        message_id="<123@example.com>",
        subject="Junior Frontend Developer",
        sender="Talent Team <talent@google.com>",
        recipient="paul@example.com",
        received_at=datetime.now(timezone.utc),
        raw_body="""
            Junior Frontend Developer

            OpenAI

            Orlando, FL

            Salary: $180,000 - $220,000

            Remote

            Jane Smith
            
            Senior Recruiter

            OpenAI
            
            """,
                )