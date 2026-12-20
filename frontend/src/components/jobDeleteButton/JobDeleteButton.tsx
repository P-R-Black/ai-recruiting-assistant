import { useState } from "react";
import { useDeleteJob } from "../../hooks/useDeleteJob";

type JobDeleteButtonProps = {
    jobId: string;
};

export function JobDeleteButton({ jobId }: JobDeleteButtonProps) {
    const deleteJob = useDeleteJob();
    const [isModalOpen, setIsModalOpen] = useState(false);

    function handleDelete() {
        deleteJob.mutate(jobId, {
            onSuccess: () => {
                setIsModalOpen(false);
            },
        });
    }

    return (
        <>
            <button
                style={styles.cardButton}
                type="button"
                onClick={() => setIsModalOpen(true)}
                disabled={deleteJob.isPending}
            >
                Delete Job
            </button>

            {isModalOpen && (
                <div style={styles.overlay}>
                    <div
                        style={styles.modal}
                        role="dialog"
                        aria-modal="true"
                        aria-labelledby="delete-modal-title"
                        aria-describedby="delete-modal-description"
                    >
                        <h2 id="delete-modal-title" style={styles.modalTitle}>
                            Delete Job?
                        </h2>

                        <p
                            id="delete-modal-description"
                            style={styles.modalDescription}
                        >
                            Are you sure you want to delete this job? <br />This action cannot be undone.

                        </p>

                        {deleteJob.isError && (
                            <p role="alert" style={styles.errorMessage}>
                                Unable to delete this job. Please try again.
                            </p>
                        )}

                        <div style={styles.modalActions}>
                            <button
                                type="button"
                                style={styles.cancelButton}
                                onClick={() => setIsModalOpen(false)}
                                disabled={deleteJob.isPending}
                            >
                                Cancel
                            </button>

                            <button
                                type="button"
                                style={styles.confirmButton}
                                onClick={handleDelete}
                                disabled={deleteJob.isPending}
                            >
                                {deleteJob.isPending
                                    ? "Deleting..."
                                    : "Delete Job"}
                            </button>
                        </div>
                    </div>
                </div>
            )}
        </>
    );
}

const styles = {
    cardButton: {
        alignItems: "center",
        backgroundColor: "var(--primary-text)",
        border: "none",
        borderRadius: "5px",
        color: "var(--secondary-text)",
        cursor: "pointer",
        display: "flex",
        fontSize: ".75rem",
        height: ".90rem",
        justifyContent: "center",
        padding: "0.05rem 0.50rem",
        textDecoration: "none",
        width: "auto",
        zIndex: "1",
    },

    overlay: {
        position: "fixed" as const,
        inset: 0,
        backgroundColor: "rgba(0, 0, 0, 0.55)",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        zIndex: 1000,
    },

    modal: {
        backgroundColor: "var(--bg)",
        borderRadius: "10px",
        color: "var(--primary-text)",
        padding: "1.5rem",
        width: "90%",
        maxWidth: "400px",
        boxShadow: "0 4px 20px rgba(0, 0, 0, 0.25)",
        border: "2px solid red",
    },

    modalTitle: {
        margin: "0 0 1rem",
        fontSize: "1.25rem",
        color: "var(--primary-text)",
    },

    modalDescription: {
        margin: "0 0 1.5rem",
        fontSize: ".95rem",
        lineHeight: 1.5,
        color: "var(--primary-text)",
    },

    errorMessage: {
        color: "var(--danger)",
        fontSize: ".85rem",
        marginBottom: "1rem",
    },

    modalActions: {
        display: "flex",
        justifyContent: "center",
        gap: ".75rem",
    },

    cancelButton: {
        padding: ".5rem 1rem",
        border: "1px solid var(--primary-text)",
        borderRadius: "5px",
        backgroundColor: "transparent",
        color: "var(--primary-text)",
        cursor: "pointer",
    },

    confirmButton: {
        padding: ".5rem 1rem",
        border: "none",
        borderRadius: "5px",
        backgroundColor: "#c0392b",
        color: "#ffffff",
        cursor: "pointer",
    },
};