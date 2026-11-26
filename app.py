import json
import streamlit as st
from recommender import CareerRecommender, TRAIT_KEYS, TRAIT_LABELS
from styles import RESPONSIVE_CSS

st.set_page_config(
    page_title="CareerCompass — Smart Occupation Recommender",
    page_icon="🧭",
    layout="wide",
)
st.markdown(RESPONSIVE_CSS, unsafe_allow_html=True)

SKILL_OPTIONS = [
    "Python",
    "JavaScript",
    "SQL",
    "HTML/CSS",
    "Figma & Prototyping",
    "Statistics & Linear Algebra",
    "Linux",
    "Networking",
    "Git",
    "Excel / Power BI",
    "Leadership & Decision Making",
]

st.title("🧭 CareerCompass — Occupation Recommendation Engine")
st.caption("Answer 6 quick assessment questions to discover your top-matched occupations and skill roadmap.")

with st.form("career_quiz_form"):
    st.subheader("Step 1: Rate Your Natural Interests & Strengths (1 = Low, 5 = High)")
    c1, c2 = st.columns(2, gap="medium")

    with c1:
        coding_logic = st.slider(
            "1. How much do you enjoy building software, writing code, and solving logic puzzles?",
            1, 5, 4,
        )
        data_math = st.slider(
            "2. How comfortable are you analyzing data, statistics, and mathematical patterns?",
            1, 5, 3,
        )
        visual_design = st.slider(
            "3. How much do you enjoy visual aesthetics, layouts, colors, and user experience?",
            1, 5, 3,
        )

    with c2:
        people_leadership = st.slider(
            "4. How confident are you leading teams, presenting ideas, and coordinating people?",
            1, 5, 4,
        )
        security_systems = st.slider(
            "5. How interested are you in networks, operating systems, servers, and cybersecurity?",
            1, 5, 3,
        )
        field_discipline = st.slider(
            "6. How strongly do you prefer high-discipline, structured, mission-driven environments?",
            1, 5, 3,
        )

    st.subheader("Step 2: Current Skills & Work Style Preference")
    s1, s2 = st.columns([1.4, 1], gap="medium")
    with s1:
        selected_skills = st.multiselect(
            "Select skills you already know or are currently learning:",
            SKILL_OPTIONS,
            default=["Python", "SQL", "Git"],
        )
    with s2:
        work_style = st.selectbox(
            "Preferred Work Environment",
            ["Any", "Product", "Research", "Leadership", "Discipline", "Automation"],
        )

    submitted = st.form_submit_button("Find My Best Occupation", type="primary")

if not submitted:
    st.info("Adjust the sliders above and click **Find My Best Occupation** to generate your career match report.")
    st.stop()

user_traits = {
    "coding_logic": float(coding_logic),
    "data_math": float(data_math),
    "visual_design": float(visual_design),
    "people_leadership": float(people_leadership),
    "security_systems": float(security_systems),
    "field_discipline": float(field_discipline),
}

recommender = CareerRecommender()
ranked_matches = recommender.recommend(
    user_traits=user_traits,
    current_skills=selected_skills,
    preferred_work_style=work_style,
)

best = ranked_matches[0]
st.markdown(
    f"""
    <div class="top-match-card">
        <p class="top-match-title">🏆 #1 Recommended Occupation: {best.occupation.title} ({best.match_score}% Match)</p>
        <p class="top-match-sub">{best.occupation.summary}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

col_chart, col_detail = st.columns([1, 1.15], gap="large")

with col_chart:
    st.subheader("All Occupation Match Scores")
    chart_data = {m.occupation.title: m.match_score for m in ranked_matches}
    st.bar_chart(chart_data, use_container_width=True)

    st.subheader("Your Trait Profile")
    profile_chart = {TRAIT_LABELS[k]: user_traits[k] for k in TRAIT_KEYS}
    st.bar_chart(profile_chart, use_container_width=True)

with col_detail:
    st.subheader("Top 3 Career Paths & Skill Gap Roadmap")
    for idx, match in enumerate(ranked_matches[:3], start=1):
        with st.expander(f"#{idx} {match.occupation.title} — {match.match_score}% Match", expanded=(idx == 1)):
            st.write(f"**Category:** {match.occupation.category} | **Work Style:** {match.occupation.work_style}")
            st.write("**Why It Fits You:**")
            for reason in match.top_reasons:
                st.write(f"- {reason}")

            st.write(f"**Entry-Level Roles:** {', '.join(match.occupation.entry_roles)}")

            if match.matched_skills:
                st.write(f"**Skills You Already Have:** {', '.join(match.matched_skills)}")
            if match.missing_skills:
                pills = "".join(f'<span class="skill-pill">{s}</span>' for s in match.missing_skills)
                st.markdown(f"**Recommended Skills to Learn Next:**<br>{pills}", unsafe_allow_html=True)

report_json = [
    {
        "rank": idx,
        "occupation": m.occupation.title,
        "category": m.occupation.category,
        "match_score": m.match_score,
        "entry_roles": m.occupation.entry_roles,
        "skills_to_learn": m.missing_skills,
    }
    for idx, m in enumerate(ranked_matches[:5], start=1)
]

st.download_button(
    "Download My Career Report (JSON)",
    data=json.dumps(report_json, indent=2),
    file_name="career_compass_report.json",
    mime="application/json",
)