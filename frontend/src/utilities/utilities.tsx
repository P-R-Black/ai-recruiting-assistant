import type { Job, SalaryPeriod } from "../types";


const formatCurrency = (currency: string) => {
    if (!currency) {
        return "Not listed"
    }

    if (currency === "USD") {
        return "$"
    }

    if (currency === "EUR") {
        return "€"
    }

    if (currency === "GBP") {
        return "£"
    }

    return currency
}


export const formatSalary = (job: Job) => {
    if (
        job.salary_min === null && job.salary_max === null
    ) {
        return "Not listed";
    }

    const currency = job.salary_currency ?? "";
    const currency_symbol = formatCurrency(currency);

    let salary: string;

    if (
        job.salary_min !== null && job.salary_max !== null
    ) {
        salary = `${currency_symbol}${job.salary_min.toLocaleString()} - ${currency_symbol}${job.salary_max.toLocaleString()}`;
    } else if (job.salary_min !== null) {
        salary = `${currency_symbol}${job.salary_min.toLocaleString()}`;
    } else {
        salary = `${currency_symbol}${job.salary_max?.toLocaleString()}`;
    }

    const periodLabels: Record<SalaryPeriod, string> = {
        hourly: "/hr",
        weekly: "/week",
        annual: "/year",
        monthly: "/month",
        unknown: "",
    };

    const period = job.salary_period == null ? "unknown" : job.salary_period;
    return `${salary}${periodLabels[period] ? ` ${periodLabels[period]}` : ""}`;
};