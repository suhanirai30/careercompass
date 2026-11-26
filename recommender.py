from __future__ import annotations
from dataclasses import dataclass
import math
from typing import Dict, List


TRAIT_KEYS: List[str] = [
    "coding_logic",
    "data_math",
    "visual_design",
    "people_leadership",
    "security_systems",
    "field_discipline",
]

TRAIT_LABELS: Dict[str, str] = {
    "coding_logic": "Software & Logic Building",
    "data_math": "Data, Math & Analytics",
    "visual_design": "Visual Design & User Experience",
    "people_leadership": "Communication & Leadership",
    "security_systems": "Systems, Networks & Security",
    "field_discipline": "Structured Discipline & Operations",
}


@dataclass
class OccupationProfile:
    title: str
    category: str
    summary: str
    ideal_traits: Dict[str, float]
    core_skills: List[str]
    entry_roles: List[str]
    work_style: str


@dataclass
class MatchResult:
    occupation: OccupationProfile
    match_score: float
    top_reasons: List[str]
    missing_skills: List[str]
    matched_skills: List[str]


OCCUPATIONS: List[OccupationProfile] = [
    OccupationProfile(
        title="Full-Stack Software Engineer",
        category="Software Engineering",
        summary="Builds end-to-end web applications, APIs, databases, and interactive user interfaces.",
        ideal_traits={
            "coding_logic": 5.0,
            "data_math": 3.0,
            "visual_design": 3.5,
            "people_leadership": 3.0,
            "security_systems": 3.0,
            "field_discipline": 3.0,
        },
        core_skills=["Python / JavaScript", "SQL & Databases", "REST APIs", "Git & Deployment", "System Design"],
        entry_roles=["Junior Full-Stack Developer", "Backend Developer", "Software Development Engineer (SDE-1)"],
        work_style="Collaborative product teams, iterative sprint delivery",
    ),
    OccupationProfile(
        title="AI / Machine Learning Engineer",
        category="Artificial Intelligence",
        summary="Designs, trains, and deploys predictive models, computer vision pipelines, and intelligent apps.",
        ideal_traits={
            "coding_logic": 4.5,
            "data_math": 5.0,
            "visual_design": 2.0,
            "people_leadership": 2.5,
            "security_systems": 2.5,
            "field_discipline": 3.5,
        },
        core_skills=["Python", "Statistics & Linear Algebra", "Scikit-Learn / PyTorch", "Data Preprocessing", "Model Evaluation"],
        entry_roles=["Junior ML Engineer", "AI Developer", "Applied Data Scientist"],
        work_style="Research-to-production experimentation and metrics optimization",
    ),
    OccupationProfile(
        title="Data Analyst & Business Intelligence Specialist",
        category="Data & Analytics",
        summary="Transforms raw organizational data into dashboards, KPI insights, and strategic decisions.",
        ideal_traits={
            "coding_logic": 3.0,
            "data_math": 5.0,
            "visual_design": 3.5,
            "people_leadership": 4.0,
            "security_systems": 2.0,
            "field_discipline": 3.5,
        },
        core_skills=["SQL", "Excel / Power BI / Tableau", "Python (Pandas)", "Data Storytelling", "Business Metrics"],
        entry_roles=["Data Analyst", "BI Analyst", "Product Analyst"],
        work_style="Cross-functional reporting and stakeholder decision support",
    ),
    OccupationProfile(
        title="UI/UX & Product Designer",
        category="Design & Product",
        summary="Crafts intuitive user journeys, wireframes, design systems, and visually compelling interfaces.",
        ideal_traits={
            "coding_logic": 2.5,
            "data_math": 2.0,
            "visual_design": 5.0,
            "people_leadership": 4.0,
            "security_systems": 1.5,
            "field_discipline": 3.0,
        },
        core_skills=["Figma & Prototyping", "Design Systems", "User Research", "HTML/CSS Fundamentals", "Visual Hierarchy"],
        entry_roles=["UI/UX Designer", "Product Designer", "Frontend UI Specialist"],
        work_style="Creative studio collaboration, user testing, and rapid prototyping",
    ),
    OccupationProfile(
        title="Cybersecurity & SOC Analyst",
        category="Security & Infrastructure",
        summary="Protects networks, audits vulnerabilities, monitors threats, and responds to security incidents.",
        ideal_traits={
            "coding_logic": 3.5,
            "data_math": 3.0,
            "visual_design": 1.5,
            "people_leadership": 2.5,
            "security_systems": 5.0,
            "field_discipline": 4.5,
        },
        core_skills=["Networking (TCP/IP)", "Linux Administration", "Vulnerability Assessment", "SIEM & Log Analysis", "Python Scripting"],
        entry_roles=["SOC Analyst (Tier 1)", "Information Security Analyst", "Junior Penetration Tester"],
        work_style="High-alert defensive monitoring and structured incident protocols",
    ),
    OccupationProfile(
        title="Cloud & DevOps Engineer",
        category="Cloud & Infrastructure",
        summary="Automates CI/CD pipelines, manages cloud servers, containers, and ensures high system uptime.",
        ideal_traits={
            "coding_logic": 4.0,
            "data_math": 2.5,
            "visual_design": 1.5,
            "people_leadership": 3.0,
            "security_systems": 5.0,
            "field_discipline": 4.0,
        },
        core_skills=["Linux & Bash", "Docker & Kubernetes", "AWS / Azure / GCP", "CI/CD Pipelines", "Networking"],
        entry_roles=["Junior DevOps Engineer", "Cloud Support Associate", "Site Reliability Intern"],
        work_style="Automation-first infrastructure reliability and deployment engineering",
    ),
    OccupationProfile(
        title="Product Manager (Technical)",
        category="Management & Strategy",
        summary="Defines product roadmaps, bridges engineering and design teams, and prioritizes user value.",
        ideal_traits={
            "coding_logic": 3.0,
            "data_math": 3.5,
            "visual_design": 3.5,
            "people_leadership": 5.0,
            "security_systems": 2.0,
            "field_discipline": 4.0,
        },
        core_skills=["Product Roadmapping", "User Interviews", "Agile / Scrum", "Data-Driven Prioritization", "Stakeholder Communication"],
        entry_roles=["Associate Product Manager (APM)", "Business Analyst", "Product Operations Analyst"],
        work_style="High-communication leadership across engineering, design, and business",
    ),
    OccupationProfile(
        title="Defence Technical Officer / Government IT Specialist",
        category="Public Service & Operations",
        summary="Leads mission-critical technical operations, communications, and disciplined administrative systems.",
        ideal_traits={
            "coding_logic": 3.0,
            "data_math": 3.0,
            "visual_design": 1.5,
            "people_leadership": 5.0,
            "security_systems": 4.0,
            "field_discipline": 5.0,
        },
        core_skills=["Leadership & Decision Making", "Computer Networks & Systems", "Operational Planning", "General Aptitude & Reasoning", "Team Management"],
        entry_roles=["Commissioned Technical/Logistics Officer", "NIC / PSU IT Officer", "Systems Administrator"],
        work_style="High-discipline leadership, structured service, and operational command",
    ),
]


class CareerRecommender:
    """Scores and ranks occupations using cosine similarity + trait alignment."""

    @staticmethod
    def _cosine_similarity(vec_a: List[float], vec_b: List[float]) -> float:
        dot = sum(a * b for a, b in zip(vec_a, vec_b))
        norm_a = math.sqrt(sum(a * a for a in vec_a))
        norm_b = math.sqrt(sum(b * b for b in vec_b))
        if norm_a == 0.0 or norm_b == 0.0:
            return 0.0
        return dot / (norm_a * norm_b)

    def recommend(
        self,
        user_traits: Dict[str, float],
        current_skills: List[str],
        preferred_work_style: str = "Any",
    ) -> List[MatchResult]:
        user_vec = [float(user_traits.get(k, 3.0)) for k in TRAIT_KEYS]
        normalized_user_skills = {s.strip().lower() for s in current_skills}
        results: List[MatchResult] = []

        for occ in OCCUPATIONS:
            occ_vec = [float(occ.ideal_traits[k]) for k in TRAIT_KEYS]
            cos_sim = self._cosine_similarity(user_vec, occ_vec)

            # Penalize large gaps on traits the occupation heavily requires (>= 4.5)
            penalty = 0.0
            for k in TRAIT_KEYS:
                req = occ.ideal_traits[k]
                usr = float(user_traits.get(k, 3.0))
                if req >= 4.5 and usr < req:
                    penalty += (req - usr) * 0.035

            style_bonus = 0.03 if (
                preferred_work_style != "Any"
                and preferred_work_style.lower() in occ.work_style.lower()
            ) else 0.0

            raw_score = max(0.0, min(1.0, cos_sim - penalty + style_bonus))
            match_pct = round(raw_score * 100.0, 1)

            # Identify top 2 aligned traits for explainability
            trait_alignments = sorted(
                TRAIT_KEYS,
                key=lambda k: min(float(user_traits.get(k, 3.0)), occ.ideal_traits[k]),
                reverse=True,
            )
            top_reasons = [
                f"Strong alignment in {TRAIT_LABELS[k]} ({user_traits.get(k, 3.0):.0f}/5 vs role target {occ.ideal_traits[k]:.1f}/5)"
                for k in trait_alignments[:2]
            ]

            matched_skills = [
                skill
                for skill in occ.core_skills
                if any(u in skill.lower() or skill.lower() in u for u in normalized_user_skills)
            ]
            missing_skills = [skill for skill in occ.core_skills if skill not in matched_skills]

            results.append(
                MatchResult(
                    occupation=occ,
                    match_score=match_pct,
                    top_reasons=top_reasons,
                    missing_skills=missing_skills,
                    matched_skills=matched_skills,
                )
            )

        results.sort(key=lambda r: r.match_score, reverse=True)
        return results