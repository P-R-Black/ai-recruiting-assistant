export const ROLE_COLORS: Record<string, string> = {
    "backend": "#10b981",
    "frontend": "#f2ab1c",
    "full_stack": "#f31515",
    "non_software": "#090162",
    "software": "#41085f",
    "software_engineer": "#41085f",
    "unknown": "#7f7d7d",
};


export const roleTypes: Record<string, string> = {
    "backend": "Backend",
    "frontend": "Frontend",
    "full_stack": "Full Stack",
    "non_software": "Non Software",
    "unknown": "Unknown",
    "software": "Software Engineer",
    "software_engineer": "Software Engineer",
}

export const resumeRecommendations: Record<string, string> = {
    "backend": "Backend",
    "frontend": "Frontend",
    "full_stack": "Full Stack",
    "non_software": "Non Software",
    "unknown": "Unknown",
}


export const FILTER_OPTIONS = [
    { value: "backend", label: "Backend" },
    { value: "frontend", label: "Frontend" },
    { value: "full_stack", label: "Full Stack" },
    { value: "non_software", label: "Non Software" },
    { value: "software", label: "Software" },
    { value: "software_engineer", label: "Software Engineer" },
    { value: "unknown", label: "Unknown" },
];

export const RELEVANCE_OPTIONS = [
    // { value: "all", label: "All Jobs" },
    { value: "relevant", label: "Relevant" },
    { value: "not_relevant", label: "Not Relevant" },

]


export const RESUME_OPTIONS = [
    { value: "backend", label: "Backend" },
    { value: "frontend", label: "Frontend" },
    { value: "full_stack", label: "Full Stack" },
    { value: "non_software", label: "Non Software" },
    { value: "unknown", label: "Unknown" },

]

export const EMPLOYMENT_TYPES: Record<string, string> = {
    "full_time": "Full Time",
    "part_time": "Part Time",
    "contract": "Contract",
    "temporary": "Temporary",
    "freelance": "Freelance",
    "intern": "Internship",
    "unknown": "Unknown"
};

export const WORK_LOCATIONS: Record<string, string> = {
    "remote": "Remote",
    "hybrid": "Hybrid",
    "onsite": "Onsite",
    "unknown": "Unknown"
};