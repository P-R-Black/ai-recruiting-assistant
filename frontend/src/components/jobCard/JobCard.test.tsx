import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { MemoryRouter } from "react-router";
import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";


import { JobCard } from "./JobCard";
import type { Job } from "../../types";


const job: Job = {
    id: "1",
    title: "Frontend Developer",
    company: "Acme Inc.",
    location: "Orlando, FL",
    employment_type: null,
    work_location: null,
    recruiter_name: null,
    salary_min: 80,
    salary_max: 120,
    salary_currency: "USD",
    salary_period: "annual",
    description: "Frontend development role",
    job_url: "https://example.com/job/1",
    source: "mail",
    status: "new",
    email_id: null,
    fingerprint: "a".repeat(64),
    role_type: "frontend",
    recommended_resume: "frontend",
    is_relevant: true,
    created_at: "",
    updated_at: ""
};

function renderJobCard(job: Job) {
    const queryClient = new QueryClient({
        defaultOptions: {
            queries: {
                retry: false,
            },
            mutations: {
                retry: false,
            },
        },
    });

    return render(
        <QueryClientProvider client={queryClient}>
            <MemoryRouter>
                <JobCard job={job} />
            </MemoryRouter>
        </QueryClientProvider>
    );
}

describe("JobCard", () => {
    it("renders job information", () => {
        renderJobCard(job);

        expect(
            screen.getByText("Acme Inc.")
        ).toBeInTheDocument();

        expect(
            screen.getByRole("heading", {
                name: "Frontend Developer",
            })
        ).toBeInTheDocument();

        const role = screen.getByText("Role:").closest("p")
        expect(
            role
        ).toHaveTextContent("Role: Frontend");

        const recommendedResume = screen
            .getByText("Recommended Resume:")
            .closest("p");

        expect(recommendedResume).toHaveTextContent(
            "Recommended Resume: Frontend"
        );

        const relevant = screen.getByText("Relevant:").closest("p")
        expect(
            relevant
        ).toHaveTextContent("Relevant: Yes");

        expect(
            screen.getByText(/Orlando, FL/)
        ).toBeInTheDocument();
    });

    it("formats a USD salary range", () => {
        renderJobCard(job);

        const salary = screen.getByText((_, element) => {
            return (
                element?.tagName.toLowerCase() === "p" &&
                element.textContent?.includes("$80 - $120 /year") === true
            );
        });

        expect(salary).toBeInTheDocument();
    });

    it("shows Not listed when salary is missing", () => {
        const jobWithoutSalary: Job = {
            ...job,
            salary_min: null,
            salary_max: null,
            salary_currency: null,
            salary_period: null,
        };

        renderJobCard(jobWithoutSalary);

        expect(
            screen.getByText(/Not listed/)
        ).toBeInTheDocument();
    });

    it("formats EUR salaries with the euro symbol", () => {
        const euroJob: Job = {
            ...job,
            salary_min: 70,
            salary_max: 90,
            salary_currency: "EUR",
            salary_period: "annual",
        };

        renderJobCard(euroJob);

        expect(
            screen.getByText("€70 - €90 /year")
        ).toBeInTheDocument();
    });

    it("formats GBP salaries with the pound symbol", () => {
        const poundJob: Job = {
            ...job,
            salary_min: 70,
            salary_max: 90,
            salary_currency: "GBP",
            salary_period: "annual",
        };

        renderJobCard(poundJob);

        expect(
            screen.getByText("£70 - £90 /year")
        ).toBeInTheDocument();
    });

    it("truncates a long company name", () => {
        const longCompany =
            "This Is An Extremely Long Company Name That Should Be Truncated";

        const longCompanyJob: Job = {
            ...job,
            company: longCompany,
        };

        renderJobCard(longCompanyJob);


        expect(
            screen.getByText("This Is An Extremely L...")
        ).toBeInTheDocument();

        expect(
            screen.queryByText(longCompany)
        ).not.toBeInTheDocument();
    });



    it("renders a link to the job details page", () => {
        renderJobCard(job);


        const link = screen.getByRole("link", {
            name: "Details",
        });


        expect(link).toHaveAttribute("href", `/jobs/${job.id}`);
    });

    it("formats an annual USD salary range", () => {
        renderJobCard(job);

        expect(
            screen.getByText("$80 - $120 /year")
        ).toBeInTheDocument();
    });
    it("formats an hourly salary range", () => {
        const hourlyJob: Job = {
            ...job,
            salary_min: 60,
            salary_max: 85,
            salary_period: "hourly",
        };

        renderJobCard(hourlyJob);

        expect(
            screen.getByText("$60 - $85 /hr")
        ).toBeInTheDocument();
    });

    it("formats a weekly salary", () => {
        const weeklyJob: Job = {
            ...job,
            salary_min: 1000,
            salary_max: null,
            salary_period: "weekly",
        };

        renderJobCard(weeklyJob);

        expect(
            screen.getByText("$1,000 /week")
        ).toBeInTheDocument();
    });

    it("formats a monthly salary", () => {
        const monthlyJob: Job = {
            ...job,
            salary_min: 5000,
            salary_max: null,
            salary_period: "monthly",
        };

        renderJobCard(monthlyJob);

        expect(
            screen.getByText("$5,000 /month")
        ).toBeInTheDocument();
    });

    it("does not display a period when salary period is unknown", () => {
        const unknownPeriodJob: Job = {
            ...job,
            salary_min: 60000,
            salary_max: null,
            salary_period: "unknown",
        };

        renderJobCard(unknownPeriodJob);

        expect(
            screen.getByText("$60,000")
        ).toBeInTheDocument();
    });

});