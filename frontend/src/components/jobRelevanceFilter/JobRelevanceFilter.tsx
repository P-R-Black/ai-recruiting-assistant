import { RELEVANCE_OPTIONS } from "../../constants/constants";

type RelevanceFilterProps = {
    value: string;
    onChange: (value: string) => void;
    ariaLabel: string;
};

export function JobRelevanceFilter({
    value,
    onChange,
    ariaLabel
}: RelevanceFilterProps) {


    return (
        <select
            style={styles.select}
            value={value}
            onChange={(e) => onChange(e.target.value)}
            aria-label={ariaLabel}
        >
            <option value="all">All Jobs</option>
            {RELEVANCE_OPTIONS.map((option) => (
                <option key={option.value} value={option.value} >{option.label}</option>
            ))}

        </select>
    );
}

const styles = {
    select: {
        background: "#fff",
        border: "1.5px solid #e2e8f0",
        borderRadius: 8,
        color: "#000000",
        cursor: "pointer",
        fontSize: 14,
        minWidth: 160,
        outline: "none",
        padding: "10px 14px",
        marginRight: 18,

    }
}