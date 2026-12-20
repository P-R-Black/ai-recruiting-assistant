import json
from pathlib import Path
import pytest
from bs4 import BeautifulSoup

from app.job_page.retriever import retrieve_job_page
from app.job_page.parsers.glassdoor import JobPageResponse
from app.job_page.parsers.helpers.common import (
    find_job_posting, 
    parse_description_html, 
    parse_description_text,
    score_parsed,
    build_candidates,
    parse_description_text,
    parse_description_html,
    ParsedDescription,
    )
from app.job_page.schema import (
    JobPageProcessingResponse,
    RetrievedJobPage,
)
from app.job_page.service import process_job_page

from app.job_page.parsers.ziprecruiter import ZipRecruiterJobPageExtractor

import app.job_page.parsers.helpers.common as common
from app.job_page import service as job_page_service


zip_one = "https://www.ziprecruiter.com/jobs/v2/eyJsaXN0aW5nX2tleSI6InIxbEpoWUdVZ0M5U2ZHVXVENFF2b2ciLCJtYXRjaF9pZCI6IjAxYTIyM2M1LTJkZmMtNzM3Ni04ODQxLTg1ODYxYWE4ODUwMyIsImJpZF90cmFja2luZ19kYXRhIjoiQUFHaUdOZFprUmZMMzdIZ3dnRkV6R1NPY2l5SkVKekxrZnlpUE1vbW1UYk93UHZkN2VfcVZxdGdRMmJlQm1laW5MVjU1cXdleVNReEFpZnIiLCJzb3VyY2VfcGxhY2VtZW50X2lkIjo0MzAyNH0=?tsid=111000153"
zip_two = "https://www.ziprecruiter.com/jobs/v2/eyJsaXN0aW5nX2tleSI6Iks2ei1wWENQX1I0b2hELUhxUko1VEEiLCJtYXRjaF9pZCI6IjAxYTE0ZjRhLThkYjYtNzQ1OS1hODZhLTRjNjc5MjM0YTdmNyIsImJpZF90cmFja2luZ19kYXRhIjoiQUFGRGp2UXBobzF5SmJjSnl5LWE4NGtQSXZoUVdQMF95WkZkUWRIZVZUWG90N3ZaY1BLcmNtUlNPcGplU2hJWUE4TjhPXzBXYXNNb0RvdkkiLCJzb3VyY2VfcGxhY2VtZW50X2lkIjo0MzAyNH0=?tsid=111000153"
zip_three ="https://app.workada.com/apply?project_code=R53QG7VY&posting_id=2453110c-6302-479c-a085-6196247139be&utm_source=theworkapp&pcid=6b130d334c659f43d5019bef"


# def test_job_service_sample_test():

#     url = zip_two

#     page = retrieve_job_page(url)

#     # soup = BeautifulSoup(page.html, "html.parser")

#     # for script in soup.find_all(
#     #     "script",
#     #     type="application/ld+json",
#     # ):
#     #     try:
#     #         data = json.loads(script.string or script.get_text())
#     #     except json.JSONDecodeError:
#     #         continue

#     #     postings = data if isinstance(data, list) else [data]

#     #     for posting in postings:
#     #         if isinstance(posting, dict) and posting.get("@type") == "JobPosting":
#     #             print("\nJOB POSTING STRUCTURED DATA")
#     #             print(json.dumps(posting, indent=4))


#     print("Status:", page.status_code)
#     print("Requested URL:", page.requested_url)
#     print("Final URL:", page.final_url)
#     print("Title:", page.title)
#     print("HTML length:", len(page.html or ""))
#     print("HTML preview:", (page.html or "")[:1000])

#     html = page.html or ""
#     html_lower = html.lower()

#     markers = [
#         "jobposting",
#         '"description"',
#         "description__text",
#         "show-more-less-html",
#         "job-details",
#         "authwall",
#         "uas/login",
#         "sign in",
#         "join linkedin",
#         "job is no longer available",
#         "<h1",
#         "<title",
#         "og:title",
#     ]

#     for marker in markers:
#         count = html_lower.count(marker.lower())

#         print(f"\nMarker: {marker}")
#         print(f"Occurrences: {count}")

#         if count:
#             index = html_lower.find(marker.lower())
#             start = max(0, index - 150)
#             end = min(len(html), index + 350)
#             print("Context:", html[start:end])


# def test_ziprecruiter_parser_against_live_url():
#     url = zip_one  # Change this to url_two or url_three to test different cases

#     retrieved_page = retrieve_job_page(url)
#     assert retrieved_page.status_code == 200

#     extractor = ZipRecruiterJobPageExtractor()
#     job = extractor.extract(retrieved_page)
#     # print(f"\nDEBUG - Job: {job}")
#     print(f"\nDEBUG - Job.description: {job.description}")
#     assert job.description
    

#     print(f"\nJob Description")
#     print(job.description)
#     print(f"\nResponsibilities")
#     print(job.responsibilities)
#     print(f"\nRequired Qualifications")
#     print(job.required_qualifications)
#     print(f"\nPreferred Qualifications")
#     print(job.preferred_qualifications)


FIXTURE_DIR = (
    Path(__file__).parent.parent
    / "fixtures"
    / "job_pages"
    / "ziprecruiter"
)


@pytest.fixture
def load_html_fixture():
    def _load(filename: str) -> str:
        return (FIXTURE_DIR / filename).read_text(encoding="utf-8")

    return _load


@pytest.mark.parametrize(
    "fixture_name",
    [
        "optum_job_1.html",
        "optum_job_2.html",
        "job_3.html",
    ],
)

def test_ziprecruiter_extractor_directly(load_html_fixture, fixture_name):

    html = load_html_fixture(fixture_name)

    page = JobPageResponse(
        requested_url="https://www.ziprecruiter.com/job-listing/test-job.htm",
        final_url="https://www.ziprecruiter.com/job-listing/test-job.htm",
        status_code=200,
        html=html,
    )

    extractor = ZipRecruiterJobPageExtractor()

    soup = BeautifulSoup(html, "html.parser")
    description_html = extractor._dom_description_html(soup)

    print("\nFixture:", fixture_name)
    print("Description HTML found:", bool(description_html))
    print("Description HTML length:", len(description_html or ""))

    result = extractor.extract(page)
    
    print("Extracted description:", bool(result.description))
    print("Extraction method:", result.extraction_method)
    print("Responsibilities:", result.responsibilities)
    print("Required:", result.required_qualifications)
    print("Preferred:", result.preferred_qualifications)



@pytest.fixture
def load_html_fixture():
    def _load(filename: str) -> str:
        return (FIXTURE_DIR / filename).read_text(encoding="utf-8")

    return _load


@pytest.mark.parametrize(
    "fixture_name",
    [
        "optum_job_1.html",
        "optum_job_2.html",
        "job_3.html",
    ],
)


def test_process_job_page_with_ziprecruiter_fixtures(
    monkeypatch,
    load_html_fixture,
    fixture_name,
):
    html = load_html_fixture(fixture_name)


    page = JobPageResponse(
        requested_url="https://www.ziprecruiter.com/job-listing/test-job.htm",
        final_url="https://www.ziprecruiter.com/job-listing/test-job.htm",
        status_code=200,
        html=html,
    )

    monkeypatch.setattr(
        job_page_service,
        "retrieve_job_page",
        lambda _: page,
    )

    result = job_page_service.process_job_page(page.requested_url)

    assert result.requested_url == page.requested_url
    assert result.final_url == page.final_url
    assert result.status_code == 200

    assert result.description
    assert result.extraction_method

    assert isinstance(result.responsibilities, list)
    assert isinstance(result.required_qualifications, list)
    assert isinstance(result.preferred_qualifications, list)


@pytest.mark.parametrize(
    ("fixture_name", "expected_responsibilities", "expected_required"),
    [
        (
            "optum_job_1.html",
            [
                # Replace these with actual items from the fixture.
            ],
            [
                # Replace these with actual items from the fixture.
            ],
        ),
        (
            "optum_job_2.html",
            [
                # Replace these with actual items from the fixture.
            ],
            [
                # Replace these with actual items from the fixture.
            ],
        ),
        (
            "job_3.html",
            [
                # Replace these with actual items from the fixture.
            ],
            [
                # Replace these with actual items from the fixture.
            ],
        ),
    ],
)


def test_process_job_page_extracts_expected_content_ziprecruiter(
    monkeypatch,
    load_html_fixture,
    fixture_name,
    expected_responsibilities,
    expected_required,
):
    html = load_html_fixture(fixture_name)

    page = JobPageResponse(
        requested_url="https://www.ziprecruiteriter.com/job-listing/test-job.htm",
        final_url="https://www.ziprecruiteriter.com/job-listing/test-job.htm",
        status_code=200,
        html=html,
    )

    monkeypatch.setattr(
        job_page_service,
        "retrieve_job_page",
        lambda _: page,
    )

    result = job_page_service.process_job_page(page.requested_url)

    for item in expected_responsibilities:
        assert item in result.responsibilities

    for item in expected_required:
        assert item in result.required_qualifications


def test_parse_description_html_preserves_full_description_ziprecruiter():
    html = """
    <div>
        <p>Introductory paragraph.</p>

        <h2>Responsibilities</h2>
        <ul>
            <li>Build APIs.</li>
            <li>Maintain services.</li>
        </ul>

        <h2>Required Qualifications</h2>
        <ul>
            <li>Experience with Python.</li>
        </ul>

        <h2>Preferred Qualifications</h2>
        <ul>
            <li>Experience with Docker.</li>
        </ul>
    </div>
    """

    result = parse_description_html(html)
    assert result.description is not None

    assert "Introductory paragraph." in result.description
    assert "Responsibilities" in result.description
    assert "Build APIs." in result.description
    assert "Required Qualifications" in result.description
    assert "Experience with Python." in result.description
    assert "Preferred Qualifications" in result.description
    assert "Experience with Docker." in result.description

    assert result.responsibilities == [
        "Build APIs.",
        "Maintain services.",
    ]
    assert result.required_qualifications == [
        "Experience with Python.",
    ]
    assert result.preferred_qualifications == [
        "Experience with Docker.",
    ]

@pytest.mark.parametrize(
    "job_type",
    [
        "JobPosting",
        "https://schema.org/JobPosting",
        "http://schema.org/JobPosting",
        "https://schema.org/JobPosting/",
    ],
)

def test_find_job_posting_recognizes_type_formats_ziprecruiter(job_type):
    data = {
        "@type": job_type,
        "title": "Software Engineer",
    }

    soup = BeautifulSoup(
        f'<script type="application/ld+json">{json.dumps(data)}</script>',
        "html.parser",
    )

    result = find_job_posting(soup)

    assert result is not None
    assert result["title"] == "Software Engineer"


def test_find_job_posting_recognizes_type_array_ziprecruiter():
    data = {
        "@type": ["Thing", "https://schema.org/JobPosting"],
        "title": "Software Engineer",
    }

    soup = BeautifulSoup(
        f'<script type="application/ld+json">{json.dumps(data)}</script>',
        "html.parser",
    )

    result = find_job_posting(soup)

    assert result is not None
    assert result["title"] == "Software Engineer"


def test_find_job_posting_finds_job_posting_in_graph_ziprecruiter():
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "name": "Example Company",
            },
            {
                "@type": "https://schema.org/JobPosting",
                "title": "Software Engineer",
            },
        ],
    }

    soup = BeautifulSoup(
        f'<script type="application/ld+json">{json.dumps(data)}</script>',
        "html.parser",
    )

    result = find_job_posting(soup)

    assert result is not None
    assert result["title"] == "Software Engineer"


def test_find_job_posting_skips_malformed_json_ziprecruiter():
    soup = BeautifulSoup(
        """
        <script type="application/ld+json">
            {"@type": "JobPosting",
        </script>
        """,
        "html.parser",
    )

    assert find_job_posting(soup) is None


def test_find_job_posting_handles_non_object_json_ziprecruiter():
    soup = BeautifulSoup(
        """
        <script type="application/ld+json">"not an object"</script>
        <script type="application/ld+json">null</script>
        """,
        "html.parser",
    )

    assert find_job_posting(soup) is None




def test_process_job_page_with_ziprecruiter_extraction(monkeypatch):
    html = """
    <div data-testid="serp-job-details-title">
        <h2>Frontend Developer</h2>
    </div>

    <h2>Job description</h2>
    <div>
        <p>Introductory paragraph.</p>

        <h2>Responsibilities</h2>
        <ul>
            <li>Build APIs.</li>
            <li>Maintain services.</li>
        </ul>

        <h2>Required Qualifications</h2>
        <ul>
            <li>Experience with Python.</li>
        </ul>

        <h2>Preferred Qualifications</h2>
        <ul>
            <li>Experience with Docker.</li>
        </ul>
    </div>
    """

    retrieved_page = RetrievedJobPage(
        requested_url=(
            "https://www.ziprecruiter.com/job-listing/example"
        ),
        final_url=(
            "https://www.ziprecruiter.com/job-listing/example"
        ),
        status_code=200,
        html=html,
    )

    monkeypatch.setattr(
        "app.job_page.service.retrieve_job_page",
        lambda url: retrieved_page,
    )

    result = process_job_page(retrieved_page.requested_url)
 
    assert result == JobPageProcessingResponse(
        requested_url=retrieved_page.requested_url,
        final_url=retrieved_page.final_url,
        status_code=200,
        # description="Introductory paragraph.",
        description=(
            "Introductory paragraph.\n\n"
            "Responsibilities\n\n"
            "• Build APIs.\n\n"
            "• Maintain services.\n\n"
            "Required Qualifications\n\n"
            "• Experience with Python.\n\n"
            "Preferred Qualifications\n\n"
            "• Experience with Docker."
        ),
        responsibilities=[
        "Build APIs.",
        "Maintain services.",
        ],
        required_qualifications=[
            "Experience with Python.",
        ],
        preferred_qualifications=[
            "Experience with Docker.",
        ],
        extraction_method="dom+html"
)




def test_parse_description_text_preserves_full_description_ziprecruiter():
    text = """
    Introductory paragraph.

    Responsibilities
    - Build APIs.
    - Maintain services.

    Required Qualifications
    - Experience with Python.

    Preferred Qualifications
    - Experience with Docker.
    """

    result = parse_description_text(text)

    assert result.description == (
        "Introductory paragraph.\n\n"
        "Responsibilities\n\n"
        "- Build APIs.\n\n"
        "- Maintain services.\n\n"
        "Required Qualifications\n\n"
        "- Experience with Python.\n\n"
        "Preferred Qualifications\n\n"
        "- Experience with Docker."
    )

    assert result.responsibilities == [
    "Build APIs",
    "Maintain services",
    ]

    assert result.required_qualifications == [
        "Experience with Python",
    ]

    assert result.preferred_qualifications == [
        "Experience with Docker",
    ]


def test_score_parsed_long_description_has_no_penalty_ziprecruiter():
    parsed = ParsedDescription(
        description="A" * 5000,
        responsibilities=[],
        required_qualifications=[],
        preferred_qualifications=[],
    )

    assert score_parsed(parsed) == 2.0


def test_score_parsed_rewards_all_populated_categories_ziprecruiter():
    parsed = ParsedDescription(
        description="Job description.",
        responsibilities=["Build APIs"],
        required_qualifications=["Python"],
        preferred_qualifications=["Docker"],
    )

    assert score_parsed(parsed) == 11.06


def test_score_parsed_penalizes_long_list_items_ziprecruiter():
    parsed = ParsedDescription(
        description="Job description.",
        responsibilities=["A" * 501],
        required_qualifications=[],
        preferred_qualifications=[],
    )

    assert score_parsed(parsed) == 4.02


def test_score_parsed_caps_long_item_penalty_ziprecruiter():
    parsed = ParsedDescription(
        description="Job description.",
        responsibilities=["A" * 501 for _ in range(5)],
        required_qualifications=[],
        preferred_qualifications=[],
    )

    assert score_parsed(parsed) == 2.1


def test_build_candidates_from_multiple_sources_ziprecruiter():
    sources = [
        ("json-ld", "<p>First description.</p>"),
        ("dom", "<p>Second description.</p>"),
    ]

    candidates = build_candidates(sources)

    methods = [candidate.method for candidate in candidates]

    assert any(method.startswith("json-ld+") for method in methods)
    assert any(method.startswith("dom+") for method in methods)


def test_build_candidates_removes_duplicates_ziprecruiter():
    description = "<p>Build and maintain APIs.</p>"

    sources = [
        ("json-ld", description),
        ("dom", description),
    ]

    candidates = build_candidates(sources)

    assert len(candidates) == 1
    assert candidates[0].method == "json-ld+html"


def test_build_candidates_preserves_priority_when_scores_tie_ziprecruiter():
    sources = [
        ("json-ld", "<p>Same description.</p>"),
        ("dom", "<p>Different description.</p>"),
    ]

    candidates = build_candidates(sources)

    best = max(candidates, key=lambda candidate: candidate.score)

    assert best.method == "json-ld+html"


def test_build_candidates_returns_empty_list_without_sources_ziprecruiter():
    candidates = build_candidates([])

    assert candidates == []


def test_build_candidates_html_candidate_receives_bonus_ziprecruiter(monkeypatch):
    html_parsed = ParsedDescription(
        description="Job description.",
        responsibilities=["Build APIs"],
        required_qualifications=[],
        preferred_qualifications=[],
    )
    text_parsed = ParsedDescription(
        description="Job description.",
        responsibilities=["Build APIs", "Maintain services"],
        required_qualifications=[],
        preferred_qualifications=[],
    )
    
    monkeypatch.setattr(
        common,
        "parse_description_html",
        lambda _: html_parsed,
    )

    monkeypatch.setattr(
        common,
        "parse_description_text",
        lambda _: text_parsed,
    )

    candidates = build_candidates([("dom", "<p>Job description.</p>")])

    html_candidate = next(c for c in candidates if c.method == "dom+html")
    text_candidate = next(c for c in candidates if c.method == "dom+text")

    assert html_candidate.score == score_parsed(html_parsed) + 0.5
    assert text_candidate.score == score_parsed(text_parsed)


def test_build_candidates_preserves_source_priority_when_scores_tie_ziprecruiter(monkeypatch):
    parsed_one = ParsedDescription(
        description="First description.",
        responsibilities=[],
        required_qualifications=[],
        preferred_qualifications=[],
    )
    parsed_two = ParsedDescription(
        description="Second description.",
        responsibilities=[],
        required_qualifications=[],
        preferred_qualifications=[],
    )

    monkeypatch.setattr(
        common,
        "parse_description_html",
        lambda _: parsed_one,
    )
    monkeypatch.setattr(
        common,
        "parse_description_text",
        lambda _: parsed_two,
    )
    monkeypatch.setattr(
        common,
        "score_parsed",
        lambda _: 2.0,
    )

    candidates = build_candidates([
        ("json-ld", "<p>First</p>"),
        ("dom", "<p>Second</p>"),
    ])

    best = max(candidates, key=lambda candidate: candidate.score)

    assert best.method == "json-ld+html"