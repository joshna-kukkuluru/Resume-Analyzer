"""Resume parsing and analysis utilities for the Flask web app."""

from __future__ import annotations

import json
import re
import uuid
from collections import Counter
from datetime import datetime
from pathlib import Path

import PyPDF2

try:
    import pdfplumber
except Exception:  # pragma: no cover - optional dependency
    pdfplumber = None

from skills import (
    CUSTOM_ROLE_EXAMPLES,
    DOMAIN_SKILL_MAP,
    GENERAL_SKILLS,
    JOB_ROLES,
    STRONG_ACTION_WORDS,
    TRENDING_RECOMMENDATIONS,
    WEAK_ACTION_WORDS,
)


SECTION_PATTERNS = {
    "Education": ["education", "academic", "qualification", "university", "college"],
    "Skills": ["skills", "technical skills", "tools", "technologies"],
    "Projects": ["projects", "portfolio", "case study"],
    "Experience": ["experience", "employment", "internship", "work history"],
    "Certifications": ["certification", "certifications", "certificate", "courses"],
    "Achievements": ["achievement", "achievements", "awards", "honors"],
}

FORMATTING_SIGNALS = {
    "missing_email": "Add a professional email address near the top.",
    "missing_phone": "Add a reachable phone number in the header.",
    "missing_link": "Add LinkedIn, GitHub, portfolio, or professional profile links.",
    "long_paragraphs": "Split dense paragraphs into short bullet points.",
    "few_bullets": "Use concise bullets to make achievements easy to scan.",
    "low_numbers": "Add metrics such as %, revenue, time saved, users, or accuracy.",
}


def extract_text_from_pdf(file_path: str | Path) -> str:
    """Extract text from a PDF using PyPDF2 first and pdfplumber as fallback."""
    file_path = Path(file_path)
    text = ""

    try:
        with file_path.open("rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += (page.extract_text() or "") + "\n"
    except Exception:
        text = ""

    if len(text.strip()) < 40 and pdfplumber is not None:
        try:
            with pdfplumber.open(str(file_path)) as pdf:
                text = "\n".join((page.extract_text() or "") for page in pdf.pages)
        except Exception:
            text = ""

    return clean_text(text)


def clean_text(text: str) -> str:
    return re.sub(r"\n{3,}", "\n\n", text or "").strip()


def find_skills(text: str, skills: list[str] | None = None) -> list[str]:
    skills = skills or GENERAL_SKILLS
    lowered = text.lower()
    found = []
    for skill in skills:
        pattern = r"(?<![a-zA-Z0-9+#.])" + re.escape(skill.lower()) + r"(?![a-zA-Z0-9+#.])"
        if re.search(pattern, lowered):
            found.append(skill)
    return sorted(set(found))


def all_role_names() -> list[str]:
    """Return predefined roles plus common custom-role examples for autocomplete."""
    return sorted(set(list(JOB_ROLES.keys()) + CUSTOM_ROLE_EXAMPLES))


def all_known_skills() -> list[str]:
    """Build one expandable skills dataset from general, role, and domain skills."""
    skills = set(GENERAL_SKILLS)
    for role in JOB_ROLES.values():
        skills.update(role["skills"])
    for domain_skills in DOMAIN_SKILL_MAP.values():
        skills.update(domain_skills)
    return sorted(skills)


def generate_role_profile(selected_role: str) -> dict:
    """Create a role profile for predefined or custom roles using keyword mapping."""
    selected_role = (selected_role or "Data Scientist").strip()
    if selected_role in JOB_ROLES:
        profile = dict(JOB_ROLES[selected_role])
        profile["source"] = "Predefined role"
        return profile

    lowered = selected_role.lower()
    expected_skills = set()
    matched_domains = []
    for keyword, skills in DOMAIN_SKILL_MAP.items():
        if keyword in lowered:
            expected_skills.update(skills)
            matched_domains.append(keyword)

    if not expected_skills:
        role_words = [word for word in re.findall(r"[a-zA-Z+#.]+", lowered) if len(word) > 2]
        for word in role_words:
            for keyword, skills in DOMAIN_SKILL_MAP.items():
                if word in keyword or keyword in word:
                    expected_skills.update(skills)
                    matched_domains.append(keyword)

    if not expected_skills:
        expected_skills.update(["communication", "problem solving", "git", "sql", "python", "teamwork"])
        matched_domains.append("general technology")

    return {
        "skills": sorted(expected_skills),
        "certifications": dynamic_certifications(selected_role, matched_domains),
        "companies": dynamic_companies(selected_role, matched_domains),
        "projects": dynamic_projects(selected_role, matched_domains),
        "source": "Custom role generated from keyword intelligence",
        "matched_domains": sorted(set(matched_domains)),
    }


def dynamic_certifications(role: str, domains: list[str]) -> list[str]:
    lowered = " ".join(domains).lower() + " " + role.lower()
    certs = []
    if "aws" in lowered or "cloud" in lowered:
        certs += ["AWS Cloud Practitioner", "AWS Solutions Architect Associate"]
    if "devops" in lowered:
        certs += ["Docker Certified Associate", "HashiCorp Terraform Associate"]
    if "cyber" in lowered or "ethical" in lowered or "network" in lowered:
        certs += ["CompTIA Security+", "Certified Ethical Hacker", "Cisco CCNA"]
    if "data" in lowered:
        certs += ["Google Data Analytics", "Databricks Data Engineer Associate"]
    if "ai" in lowered or "prompt" in lowered or "machine" in lowered:
        certs += ["DeepLearning.AI Generative AI", "Microsoft Azure AI Engineer"]
    if "flutter" in lowered or "android" in lowered:
        certs += ["Google Associate Android Developer", "Flutter and Dart Complete Guide"]
    if "sap" in lowered:
        certs += ["SAP Certified Application Associate", "SAP S/4HANA Overview"]
    return (certs or ["LinkedIn Learning role specialization", "Coursera professional certificate"])[:5]


def dynamic_projects(role: str, domains: list[str]) -> list[str]:
    lowered = " ".join(domains).lower() + " " + role.lower()
    if "devops" in lowered or "cloud" in lowered or "aws" in lowered:
        return ["Deploy a containerized app on AWS with CI/CD", "Build infrastructure using Terraform", "Create a monitoring dashboard with Prometheus and Grafana"]
    if "flutter" in lowered or "android" in lowered:
        return ["Build a Firebase-backed mobile task app", "Create a polished ecommerce mobile UI", "Integrate REST APIs with offline caching"]
    if "blockchain" in lowered:
        return ["Build a smart contract voting app", "Create a wallet-connected Web3 dashboard", "Audit a simple Solidity contract"]
    if "data engineer" in lowered:
        return ["Build an ETL pipeline with Airflow", "Create a Spark data processing job", "Design a cloud data warehouse model"]
    if "prompt" in lowered or "generative ai" in lowered:
        return ["Build a RAG chatbot over PDFs", "Create a prompt evaluation dashboard", "Deploy an LLM assistant with FastAPI"]
    return [f"Create a portfolio project for {role}", f"Build a dashboard or automation useful for {role}", f"Document a case study showing measurable {role} impact"]


def dynamic_companies(role: str, domains: list[str]) -> list[str]:
    lowered = " ".join(domains).lower() + " " + role.lower()
    if "cloud" in lowered or "aws" in lowered or "devops" in lowered:
        return ["Amazon Web Services", "Microsoft", "Accenture", "TCS Cloud", "Deloitte"]
    if "mobile" in lowered or "flutter" in lowered or "android" in lowered:
        return ["Google", "PhonePe", "Razorpay", "Swiggy", "Zoho"]
    if "cyber" in lowered or "ethical" in lowered:
        return ["Palo Alto Networks", "CrowdStrike", "Cisco", "IBM Security", "EY"]
    if "sap" in lowered:
        return ["SAP Labs", "Accenture", "IBM", "Capgemini", "Deloitte"]
    return ["Google", "Microsoft", "Amazon", "Infosys", "Wipro"]


def detect_sections(text: str) -> dict:
    lowered = text.lower()
    present = {}
    for section, keywords in SECTION_PATTERNS.items():
        present[section] = any(re.search(r"\b" + re.escape(keyword) + r"\b", lowered) for keyword in keywords)
    missing = [name for name, exists in present.items() if not exists]
    return {"present": present, "missing": missing}


def check_grammar(text: str) -> dict:
    issues = []
    checks = {
        r"\bi\b": "Capitalize the pronoun 'I'.",
        r"\bteh\b": "Possible typo: use 'the'.",
        r"\brecieve\b": "Possible typo: use 'receive'.",
        r"\bseperate\b": "Possible typo: use 'separate'.",
        r"\bexperiance\b": "Possible typo: use 'experience'.",
        r"\bmanagment\b": "Possible typo: use 'management'.",
    }
    for pattern, message in checks.items():
        if re.search(pattern, text, flags=re.IGNORECASE):
            issues.append(message)

    sentences = re.split(r"(?<=[.!?])\s+", text)
    long_sentences = [s for s in sentences if len(s.split()) > 32]
    if long_sentences:
        issues.append("Shorten long sentences for better readability.")

    return {
        "issues": issues[:8],
        "score": max(55, 100 - len(issues) * 8 - min(len(long_sentences), 5) * 4),
    }


def repeated_words(text: str) -> list[dict]:
    words = re.findall(r"\b[a-zA-Z]{4,}\b", text.lower())
    stop = {
        "with", "from", "that", "this", "have", "your", "and", "the", "for",
        "project", "projects", "skills", "experience", "education",
    }
    counts = Counter(word for word in words if word not in stop)
    return [{"word": word, "count": count} for word, count in counts.most_common(8) if count >= 4]


def weak_action_words(text: str) -> list[dict]:
    lowered = text.lower()
    results = []
    for weak, strong in WEAK_ACTION_WORDS.items():
        count = len(re.findall(r"\b" + re.escape(weak) + r"\b", lowered))
        if count:
            results.append({"weak": weak, "strong": strong, "count": count})
    return results


def formatting_issues(text: str) -> list[str]:
    issues = []
    if not re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", text):
        issues.append(FORMATTING_SIGNALS["missing_email"])
    if not re.search(r"(\+?\d[\d\s().-]{8,}\d)", text):
        issues.append(FORMATTING_SIGNALS["missing_phone"])
    if not re.search(r"(linkedin|github|portfolio|https?://)", text, re.IGNORECASE):
        issues.append(FORMATTING_SIGNALS["missing_link"])
    if any(len(line.split()) > 38 for line in text.splitlines()):
        issues.append(FORMATTING_SIGNALS["long_paragraphs"])
    if text.count("•") + text.count("- ") < 4:
        issues.append(FORMATTING_SIGNALS["few_bullets"])
    if len(re.findall(r"\d+%?|\$\d+|\d+\+", text)) < 3:
        issues.append(FORMATTING_SIGNALS["low_numbers"])
    return issues


def length_feedback(word_count: int) -> dict:
    if word_count < 280:
        return {"status": "Too Short", "message": "Add stronger project, impact, and responsibility details."}
    if word_count > 1100:
        return {"status": "Too Lengthy", "message": "Trim older or less relevant content to improve recruiter scanning."}
    return {"status": "Good", "message": "Resume length is suitable for most ATS and recruiter reviews."}


def role_match(found_skills: list[str], selected_role: str) -> dict:
    role = generate_role_profile(selected_role)
    role_skills = role["skills"]
    found_role_skills = sorted(set(found_skills).intersection(role_skills))
    missing = sorted(set(role_skills) - set(found_role_skills))
    percentage = round((len(found_role_skills) / len(role_skills)) * 100) if role_skills else 0
    return {
        "role": selected_role,
        "percentage": percentage,
        "matched": found_role_skills,
        "missing": missing,
        "recommended": missing[:8],
        "certifications": role["certifications"],
        "companies": role["companies"],
        "project_ideas": role["projects"],
        "source": role.get("source", "Predefined role"),
        "matched_domains": role.get("matched_domains", []),
        "expected_skills": role_skills,
    }


def calculate_scores(word_count: int, found_skills: list[str], sections: dict, grammar: dict,
                     ats_issues: list[str], match_percentage: int) -> dict:
    section_score = (sum(sections["present"].values()) / len(sections["present"])) * 100
    skill_score = min(100, len(found_skills) * 7)
    length_score = 90 if 280 <= word_count <= 1100 else 62
    ats_score = max(35, 100 - len(ats_issues) * 9)
    resume_score = round(
        skill_score * 0.25
        + section_score * 0.25
        + grammar["score"] * 0.15
        + length_score * 0.15
        + ats_score * 0.10
        + match_percentage * 0.10
    )
    hiring_chance = round(resume_score * 0.62 + match_percentage * 0.30 + ats_score * 0.08)
    return {
        "resume": min(100, resume_score),
        "ats": min(100, round(ats_score)),
        "grammar": grammar["score"],
        "skill": round(skill_score),
        "section": round(section_score),
        "hiring_chance": min(98, max(20, hiring_chance)),
    }


def section_quality_analysis(text: str, sections: dict, found_skills: list[str]) -> dict:
    """Score important resume sections separately for dashboard coaching."""
    word_count = len(re.findall(r"\b\w+\b", text))
    section_scores = {
        "Skills": 88 if len(found_skills) >= 8 else 68 if len(found_skills) >= 4 else 42,
        "Projects": 84 if sections["present"].get("Projects") and re.search(r"\d+%?|\d+\+", text) else 62 if sections["present"].get("Projects") else 35,
        "Experience": 82 if sections["present"].get("Experience") and word_count > 350 else 58 if sections["present"].get("Experience") else 38,
        "Education": 86 if sections["present"].get("Education") else 45,
        "Certifications": 80 if sections["present"].get("Certifications") else 40,
    }
    tips = {
        "Skills": "Group skills by language, framework, cloud, tools, and soft skills.",
        "Projects": "Add 2-3 bullets per project with problem, tools, and measurable result.",
        "Experience": "Start bullets with strong verbs and include business or technical impact.",
        "Education": "Mention degree, institution, dates, CGPA if strong, and relevant coursework.",
        "Certifications": "Add role-specific certifications or verified online course credentials.",
    }
    return {name: {"score": score, "tip": tips[name]} for name, score in section_scores.items()}


def detect_best_roles(found_skills: list[str]) -> list[dict]:
    """Suggest top career roles by comparing detected skills to every known role."""
    suggestions = []
    for role_name in all_role_names():
        profile = generate_role_profile(role_name)
        expected = set(profile["skills"])
        matched = sorted(set(found_skills).intersection(expected))
        percentage = round((len(matched) / len(expected)) * 100) if expected else 0
        suggestions.append({"role": role_name, "match": percentage, "matched": matched[:5]})
    return sorted(suggestions, key=lambda item: item["match"], reverse=True)[:3]


def trending_tools_for_role(role_data: dict, selected_role: str) -> list[str]:
    lowered = selected_role.lower() + " " + " ".join(role_data.get("matched_domains", []))
    tools = []
    for keyword, recommendations in TRENDING_RECOMMENDATIONS.items():
        if keyword in lowered:
            tools.extend(recommendations)
    if not tools:
        tools.extend(role_data["expected_skills"][:6])
    return sorted(set(tools), key=tools.index)[:10]


def sentence_improvements(weak_words: list[dict], role: str) -> list[dict]:
    improvements = []
    for item in weak_words[:5]:
        improvements.append({
            "before": f"{item['weak'].title()} on {role.lower()} tasks.",
            "after": f"{item['strong'].title()} {role.lower()} solutions with measurable results.",
        })
    if not improvements:
        improvements.append({
            "before": "Worked on multiple academic and technical projects.",
            "after": f"Built role-focused {role.lower()} projects using clear tools, measurable outcomes, and production-style documentation.",
        })
    return improvements


def learning_roadmap(role: str, missing: list[str]) -> list[dict]:
    focus = missing[:6] or ["portfolio polish", "ATS keywords", "interview practice"]
    return [
        {"level": "Beginner", "items": [f"Understand fundamentals of {role}", f"Learn {focus[0]}", "Create a clean resume skills section"]},
        {"level": "Intermediate", "items": [f"Build projects using {', '.join(focus[:3])}", "Add GitHub documentation", "Practice role-specific interview questions"]},
        {"level": "Advanced", "items": ["Deploy or publish a portfolio project", "Add metrics and case studies", "Apply to targeted companies with tailored keywords"]},
    ]


def interview_questions(role: str, role_data: dict) -> dict:
    skills = role_data["expected_skills"][:5]
    return {
        "hr": [
            "Tell me about yourself and why you are targeting this role.",
            "Describe a challenge you faced in a project and how you solved it.",
            "Why should we hire you for this position?",
            "Where do you see your career moving in the next two years?",
        ],
        "technical": [
            f"Explain a project where you used {skill}." for skill in skills[:4]
        ] + [f"How would you design a practical solution for a common {role.lower()} problem?"],
    }


def resume_template_suggestion(role: str) -> dict:
    lowered = role.lower()
    if any(key in lowered for key in ["designer", "ui", "ux", "frontend"]):
        return {"format": "Portfolio-first modern resume", "reason": "Visual roles benefit from project thumbnails, portfolio links, and design-system impact."}
    if any(key in lowered for key in ["engineer", "developer", "devops", "cloud", "cyber"]):
        return {"format": "Technical one-page ATS resume", "reason": "Engineering roles need tools, project architecture, measurable impact, and clean ATS parsing."}
    if "data" in lowered or "analyst" in lowered:
        return {"format": "Analytics case-study resume", "reason": "Data roles should highlight datasets, tools, dashboards, metrics, and decisions improved."}
    return {"format": "Hybrid skills-and-projects resume", "reason": "This format balances transferable skills, role keywords, and proof of work."}


def career_guidance(role: str, role_data: dict) -> dict:
    return {
        "path": f"Start with core {role.lower()} skills, build 2 portfolio projects, earn one trusted certification, then apply to focused entry or associate roles.",
        "salary_trend": "Demand is strongest for candidates who combine role skills with cloud, automation, analytics, or AI literacy.",
        "future_demand": "Future-ready resumes should show adaptability, deployed projects, collaboration, and measurable impact.",
        "certification_focus": role_data["certifications"][:3],
    }


def smart_suggestions_panel(role_data: dict, summary: str, projects: list[str]) -> dict:
    return {
        "Improve these skills": role_data["missing"][:5] or role_data["expected_skills"][:5],
        "Add these certifications": role_data["certifications"][:3],
        "Add these projects": projects[:3],
        "Improve your summary": [summary],
    }


def build_suggestions(found_skills: list[str], role_data: dict, sections: dict, issues: list[str],
                      weak_words: list[dict], word_count: int) -> list[str]:
    suggestions = []
    if role_data["missing"]:
        suggestions.append(
            "Add role keywords such as " + ", ".join(role_data["missing"][:5]) + " in skills, projects, or experience."
        )
    if sections["missing"]:
        suggestions.append("Create clear sections for " + ", ".join(sections["missing"][:4]) + ".")
    if weak_words:
        first = weak_words[0]
        suggestions.append(f"Replace weak wording like '{first['weak']}' with stronger verbs such as '{first['strong']}'.")
    if word_count < 280:
        suggestions.append("Expand project descriptions using action, task, result, and measurable impact.")
    if word_count > 1100:
        suggestions.append("Reduce older details and keep the resume focused on the selected role.")
    if issues:
        suggestions.append("Fix formatting basics first: " + issues[0])
    suggestions.append("Use measurable achievements, for example 'improved model accuracy by 12%' or 'reduced page load time by 30%'.")
    suggestions.append("Mirror important job description keywords naturally in the summary, skills, and project bullets.")
    return suggestions[:10]


def analyze_resume(text: str, selected_role: str = "Data Scientist") -> dict:
    text = clean_text(text)
    word_count = len(re.findall(r"\b\w+\b", text))
    found_skills = find_skills(text, all_known_skills())
    sections = detect_sections(text)
    grammar = check_grammar(text)
    repeats = repeated_words(text)
    weak_words = weak_action_words(text)
    format_issues = formatting_issues(text)
    length = length_feedback(word_count)
    role_data = role_match(found_skills, selected_role)
    scores = calculate_scores(word_count, found_skills, sections, grammar, format_issues, role_data["percentage"])
    section_quality = section_quality_analysis(text, sections, found_skills)
    top_roles = detect_best_roles(found_skills)

    strengths = []
    if found_skills:
        strengths.append(f"Detected {len(found_skills)} relevant skills including {', '.join(found_skills[:5])}.")
    if scores["ats"] >= 75:
        strengths.append("ATS readability looks strong with clear keyword signals.")
    if sections["present"].get("Projects"):
        strengths.append("Project section helps demonstrate practical ability.")
    if not strengths:
        strengths.append("The resume has a usable foundation that can improve quickly with clearer sections and keywords.")

    weaknesses = []
    if sections["missing"]:
        weaknesses.append("Missing important resume sections: " + ", ".join(sections["missing"]) + ".")
    if format_issues:
        weaknesses.extend(format_issues[:3])
    if role_data["percentage"] < 55:
        weaknesses.append("Skill alignment is below the target level for " + selected_role + ".")
    if grammar["issues"]:
        weaknesses.append("Grammar and readability need polishing.")

    suggestions = build_suggestions(found_skills, role_data, sections, format_issues, weak_words, word_count)

    experienced = bool(re.search(r"\b([2-9]|1[0-9])\+?\s*(years|yrs)\b", text.lower())) or sections["present"].get("Experience")
    headline = make_headline(found_skills, selected_role, experienced)
    summary = make_summary(found_skills, selected_role, experienced)
    roadmap = learning_roadmap(selected_role, role_data["missing"])
    questions = interview_questions(selected_role, role_data)
    projects = role_data["project_ideas"]

    return {
        "id": str(uuid.uuid4()),
        "created_at": datetime.now().strftime("%d %b %Y, %I:%M %p"),
        "selected_role": selected_role,
        "word_count": word_count,
        "candidate_type": "Experienced" if experienced else "Fresher / Entry Level",
        "scores": scores,
        "skills_found": found_skills,
        "missing_skills": role_data["missing"],
        "recommended_skills": role_data["recommended"],
        "role_match": role_data,
        "role_source": role_data["source"],
        "expected_role_skills": role_data["expected_skills"],
        "top_role_suggestions": top_roles,
        "sections": sections,
        "section_quality": section_quality,
        "grammar": grammar,
        "repeated_words": repeats,
        "weak_action_words": weak_words,
        "formatting_issues": format_issues,
        "length_feedback": length,
        "strengths": strengths,
        "weaknesses": weaknesses or ["No major weakness detected; refine keywords and metrics for a stronger impression."],
        "suggestions": suggestions,
        "career_suggestions": career_suggestions(selected_role, role_data["missing"]),
        "interview_tips": interview_tips(selected_role),
        "certifications": role_data["certifications"],
        "companies": role_data["companies"],
        "project_ideas": projects,
        "headline": headline,
        "summary": summary,
        "keyword_optimization": keyword_optimization(role_data),
        "ats_keywords": role_data["missing"][:10] or role_data["matched"][:10],
        "trending_tools": trending_tools_for_role(role_data, selected_role),
        "sentence_improvements": sentence_improvements(weak_words, selected_role),
        "learning_roadmap": roadmap,
        "interview_questions": questions,
        "template_suggestion": resume_template_suggestion(selected_role),
        "career_guidance": career_guidance(selected_role, role_data),
        "smart_panel": smart_suggestions_panel(role_data, summary, projects),
        "resume_preview": text[:3500],
    }


def make_headline(skills: list[str], role: str, experienced: bool) -> str:
    lead = "Results-driven" if experienced else "Aspiring"
    core = ", ".join(skills[:3]) if skills else "problem solving, learning agility, and teamwork"
    return f"{lead} {role} with strengths in {core}"


def make_summary(skills: list[str], role: str, experienced: bool) -> str:
    level = "professional" if experienced else "entry-level candidate"
    skill_text = ", ".join(skills[:6]) if skills else "core technical concepts and project-based learning"
    return (
        f"{level.title()} targeting {role} opportunities with hands-on exposure to {skill_text}. "
        "Focused on building practical solutions, communicating clearly, and improving outcomes through measurable work."
    )


def career_suggestions(role: str, missing: list[str]) -> list[str]:
    suggestions = [
        f"Build one portfolio project that solves a real {role.lower()} problem from data collection to final presentation.",
        "Add measurable outcomes to each project or internship bullet.",
        "Keep a one-page version ready for campus placements and a detailed version for experienced applications.",
    ]
    if missing:
        suggestions.insert(0, "Prioritize learning " + ", ".join(missing[:3]) + " over the next 30 days.")
    return suggestions


def interview_tips(role: str) -> list[str]:
    return [
        f"Prepare a 60-second answer for 'Tell me about yourself' tailored to {role}.",
        "Practice explaining your best project with problem, approach, tools, result, and lessons learned.",
        "Review role-specific fundamentals and keep 2-3 stories ready for teamwork, challenge, and leadership questions.",
    ]


def keyword_optimization(role_data: dict) -> list[str]:
    keywords = role_data["missing"][:8] or role_data["matched"][:8]
    return [f"Use keyword '{keyword}' naturally in a project, skill, or experience bullet." for keyword in keywords]


def save_report(report_dir: str | Path, analysis: dict, filename: str) -> Path:
    report_dir = Path(report_dir)
    report_dir.mkdir(parents=True, exist_ok=True)
    path = report_dir / f"{analysis['id']}.json"
    payload = {"filename": filename, "analysis": analysis}
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def load_report(report_dir: str | Path, report_id: str) -> dict | None:
    path = Path(report_dir) / f"{report_id}.json"
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def report_as_text(payload: dict) -> str:
    analysis = payload["analysis"]
    lines = [
        "Smart Resume Analyzer Report",
        f"File: {payload['filename']}",
        f"Generated: {analysis['created_at']}",
        "",
        f"Resume Score: {analysis['scores']['resume']}/100",
        f"ATS Score: {analysis['scores']['ats']}/100",
        f"Skill Match: {analysis['role_match']['percentage']}%",
        f"Hiring Chance: {analysis['scores']['hiring_chance']}%",
        "",
        "Skills Found: " + ", ".join(analysis["skills_found"]),
        "Missing Skills: " + ", ".join(analysis["missing_skills"]),
        "",
        "Suggestions:",
        *[f"- {item}" for item in analysis["suggestions"]],
        "",
        "Recommended Headline:",
        analysis["headline"],
        "",
        "Professional Summary:",
        analysis["summary"],
        "",
        "Top Suggested Career Roles:",
        *[f"- {item['role']} ({item['match']}% match)" for item in analysis.get("top_role_suggestions", [])],
        "",
        "Learning Roadmap:",
        *[
            f"- {stage['level']}: " + "; ".join(stage["items"])
            for stage in analysis.get("learning_roadmap", [])
        ],
        "",
        "Interview Questions:",
        *[f"- {item}" for item in analysis.get("interview_questions", {}).get("hr", [])],
        *[f"- {item}" for item in analysis.get("interview_questions", {}).get("technical", [])],
    ]
    return "\n".join(lines)


def roadmap_as_text(payload: dict) -> str:
    analysis = payload["analysis"]
    lines = [f"Skill Roadmap for {analysis['selected_role']}", ""]
    for stage in analysis.get("learning_roadmap", []):
        lines.append(stage["level"])
        lines.extend(f"- {item}" for item in stage["items"])
        lines.append("")
    return "\n".join(lines)


def interview_as_text(payload: dict) -> str:
    analysis = payload["analysis"]
    questions = analysis.get("interview_questions", {})
    lines = [f"Interview Questions for {analysis['selected_role']}", "", "HR Questions"]
    lines.extend(f"- {item}" for item in questions.get("hr", []))
    lines.append("")
    lines.append("Technical Questions")
    lines.extend(f"- {item}" for item in questions.get("technical", []))
    return "\n".join(lines)


def text_to_simple_pdf(title: str, text: str) -> bytes:
    """Create a lightweight single-font PDF without extra dependencies."""
    safe_lines = []
    for raw_line in text.splitlines():
        line = raw_line.encode("latin-1", "replace").decode("latin-1")
        while len(line) > 92:
            safe_lines.append(line[:92])
            line = line[92:]
        safe_lines.append(line)

    content_lines = ["BT", "/F1 11 Tf", "50 790 Td", "14 TL", f"({pdf_escape(title)}) Tj", "T*"]
    for line in safe_lines[:52]:
        content_lines.append(f"({pdf_escape(line)}) Tj")
        content_lines.append("T*")
    content_lines.append("ET")
    stream = "\n".join(content_lines).encode("latin-1")

    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 842] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Length " + str(len(stream)).encode("latin-1") + b" >>\nstream\n" + stream + b"\nendstream",
    ]
    pdf = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for index, obj in enumerate(objects, start=1):
        offsets.append(len(pdf))
        pdf.extend(f"{index} 0 obj\n".encode("latin-1"))
        pdf.extend(obj)
        pdf.extend(b"\nendobj\n")
    xref = len(pdf)
    pdf.extend(f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode("latin-1"))
    for offset in offsets[1:]:
        pdf.extend(f"{offset:010d} 00000 n \n".encode("latin-1"))
    pdf.extend(f"trailer << /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF".encode("latin-1"))
    return bytes(pdf)


def pdf_escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
