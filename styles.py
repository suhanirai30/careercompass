RESPONSIVE_CSS = """
<style>
.main .block-container {
    max-width: 1120px;
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
}

.top-match-card {
    background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
    color: #f8fafc;
    border-radius: 14px;
    padding: 1.25rem 1.4rem;
    border: 1px solid rgba(148, 163, 184, 0.25);
    margin: 0.75rem 0 1.25rem 0;
}

.top-match-title {
    font-size: clamp(1.15rem, 2.2vw, 1.6rem);
    font-weight: 700;
    margin: 0 0 0.3rem 0;
}

.top-match-sub {
    font-size: clamp(0.88rem, 1.4vw, 1rem);
    color: #cbd5e1;
    margin: 0;
}

.skill-pill {
    display: inline-block;
    padding: 0.25rem 0.65rem;
    margin: 0.2rem 0.3rem 0.2rem 0;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 600;
    background-color: rgba(59, 130, 246, 0.15);
    border: 1px solid rgba(59, 130, 246, 0.35);
}

@media (max-width: 768px) {
    .main .block-container {
        padding-left: 0.85rem;
        padding-right: 0.85rem;
    }
    .stButton > button {
        width: 100%;
    }
}
</style>
"""