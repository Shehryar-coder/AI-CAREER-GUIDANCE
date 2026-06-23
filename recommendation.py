# ─────────────────────────────────────────────────────────────────────────────
#  AI Career Guidance – Recommendation Engine
#  Rule-based scoring system with weighted skill + interest matching
# ─────────────────────────────────────────────────────────────────────────────

# Career profiles: each career has skill keywords, interest keywords, and a minimum CGPA
CAREER_PROFILES = {
    "Software Engineer": {
        "skills":    ["python", "java", "c++", "programming", "algorithms", "data structures", "web development", "javascript"],
        "interests": ["technology", "problem solving", "coding", "software", "automation", "games"],
        "min_cgpa":  2.5,
        "description": "Design, develop, and maintain software systems and applications."
    },
    "Data Scientist": {
        "skills":    ["python", "machine learning", "statistics", "data analysis", "sql", "r", "mathematics"],
        "interests": ["data", "research", "ai", "analytics", "patterns", "mathematics"],
        "min_cgpa":  2.8,
        "description": "Analyze complex data to help organizations make smarter decisions."
    },
    "AI/ML Engineer": {
        "skills":    ["machine learning", "deep learning", "python", "tensorflow", "pytorch", "mathematics", "algorithms"],
        "interests": ["ai", "research", "robotics", "automation", "future technology", "data"],
        "min_cgpa":  3.0,
        "description": "Build intelligent systems and machine learning models."
    },
    "Web Developer": {
        "skills":    ["html", "css", "javascript", "react", "nodejs", "web development", "php", "database"],
        "interests": ["design", "creativity", "internet", "technology", "user experience", "coding"],
        "min_cgpa":  2.0,
        "description": "Create and maintain websites and web applications."
    },
    "Cybersecurity Analyst": {
        "skills":    ["networking", "security", "linux", "ethical hacking", "cryptography", "python"],
        "interests": ["security", "hacking", "privacy", "technology", "problem solving", "investigation"],
        "min_cgpa":  2.5,
        "description": "Protect computer systems and networks from cyber threats."
    },
    "Database Administrator": {
        "skills":    ["sql", "database", "mysql", "oracle", "data management", "backup", "performance tuning"],
        "interests": ["data", "organization", "technology", "problem solving", "management"],
        "min_cgpa":  2.3,
        "description": "Manage and maintain database systems for organizations."
    },
    "Network Engineer": {
        "skills":    ["networking", "cisco", "routing", "switching", "linux", "troubleshooting", "tcp/ip"],
        "interests": ["networking", "technology", "infrastructure", "connectivity", "problem solving"],
        "min_cgpa":  2.3,
        "description": "Design and manage computer networks and infrastructure."
    },
    "UI/UX Designer": {
        "skills":    ["design", "figma", "adobe xd", "photoshop", "html", "css", "user research"],
        "interests": ["design", "creativity", "art", "user experience", "psychology", "aesthetics"],
        "min_cgpa":  2.0,
        "description": "Design user interfaces and experiences for digital products."
    },
    "Business Analyst": {
        "skills":    ["analysis", "excel", "communication", "sql", "documentation", "project management"],
        "interests": ["business", "management", "problem solving", "communication", "strategy", "finance"],
        "min_cgpa":  2.5,
        "description": "Bridge the gap between business needs and technical solutions."
    },
    "Cloud Engineer": {
        "skills":    ["aws", "azure", "gcp", "linux", "devops", "docker", "kubernetes", "networking"],
        "interests": ["technology", "infrastructure", "scalability", "automation", "cloud", "innovation"],
        "min_cgpa":  2.8,
        "description": "Build and manage cloud infrastructure and services."
    },
    "DevOps Engineer": {
        "skills":    ["linux", "docker", "kubernetes", "ci/cd", "git", "python", "bash", "aws"],
        "interests": ["automation", "technology", "collaboration", "infrastructure", "efficiency"],
        "min_cgpa":  2.5,
        "description": "Streamline software development and deployment processes."
    },
    "Mobile App Developer": {
        "skills":    ["android", "ios", "flutter", "react native", "kotlin", "swift", "java", "mobile"],
        "interests": ["mobile", "technology", "creativity", "apps", "user experience", "coding"],
        "min_cgpa":  2.3,
        "description": "Develop applications for smartphones and tablets."
    },
    "Game Developer": {
        "skills":    ["c++", "unity", "unreal engine", "python", "3d modeling", "physics", "graphics"],
        "interests": ["games", "creativity", "art", "technology", "entertainment", "animation"],
        "min_cgpa":  2.0,
        "description": "Create interactive games for various platforms."
    },
    "IT Project Manager": {
        "skills":    ["project management", "communication", "leadership", "planning", "agile", "scrum"],
        "interests": ["management", "leadership", "business", "technology", "team work", "organization"],
        "min_cgpa":  2.8,
        "description": "Lead IT projects and coordinate development teams."
    },
    "Embedded Systems Engineer": {
        "skills":    ["c", "c++", "microcontrollers", "electronics", "iot", "robotics", "hardware"],
        "interests": ["electronics", "robotics", "iot", "hardware", "innovation", "engineering"],
        "min_cgpa":  2.8,
        "description": "Develop software for embedded systems and IoT devices."
    },
}


def normalize(text):
    """Lowercase and strip a string for comparison."""
    return text.lower().strip()


def score_career(career_name, profile, user_skills, user_interests, cgpa):
    """
    Calculate a relevance score for a career.
    Returns a float score (higher = better match).
    """
    if cgpa < profile["min_cgpa"]:
        return 0  # Hard cutoff – CGPA too low

    score = 0.0
    user_skills_norm    = [normalize(s) for s in user_skills]
    user_interests_norm = [normalize(i) for i in user_interests]

    # Skill matching (weight: 2 per match)
    for skill in profile["skills"]:
        for user_skill in user_skills_norm:
            if skill in user_skill or user_skill in skill:
                score += 2.0
                break  # Avoid double-counting

    # Interest matching (weight: 1.5 per match)
    for interest in profile["interests"]:
        for user_interest in user_interests_norm:
            if interest in user_interest or user_interest in interest:
                score += 1.5
                break

    # CGPA bonus: extra points for high achievers in demanding careers
    if cgpa >= 3.5:
        score *= 1.2
    elif cgpa >= 3.0:
        score *= 1.1

    return score


def get_career_recommendations(skills, interests, cgpa):
    """
    Main function called by app.py.

    Parameters
    ----------
    skills    : list[str]  – skills selected by the student
    interests : list[str]  – interests selected by the student
    cgpa      : float      – student's CGPA (0.0–4.0)

    Returns
    -------
    list[str]  – ordered list of recommended career titles (best first)
    """
    scores = {}
    for career_name, profile in CAREER_PROFILES.items():
        s = score_career(career_name, profile, skills, interests, cgpa)
        if s > 0:
            scores[career_name] = s

    # Sort by score descending
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    if not ranked:
        # Fallback: return general careers if nothing matches
        return ["Software Engineer", "Web Developer", "IT Project Manager"]

    return [career for career, _ in ranked]


def get_career_description(career_name):
    """Return the description for a given career (used optionally in templates)."""
    profile = CAREER_PROFILES.get(career_name)
    return profile["description"] if profile else "A rewarding career in the technology industry."


if __name__ == "__main__":
    # Quick test
    test_skills    = ["python", "machine learning", "mathematics"]
    test_interests = ["ai", "data", "research"]
    test_cgpa      = 3.5

    results = get_career_recommendations(test_skills, test_interests, test_cgpa)
    print("Top Career Recommendations:")
    for i, career in enumerate(results[:3], 1):
        print(f"  {i}. {career} – {get_career_description(career)}")
