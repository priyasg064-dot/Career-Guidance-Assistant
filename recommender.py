import json
import re

# career: words that show interest in it
INTERESTS = {
    "Data Scientist": ["data", "maths", "math", "ai", "research"],
    "Web Developer": ["websites", "web", "coding"],
    "App Developer": ["apps", "mobile", "coding"],
    "UI/UX Designer": ["design", "drawing", "creative"],
    "Cybersecurity Analyst": ["security", "hacking", "networks"],
    "Cloud Engineer": ["cloud", "servers", "devops"],
    "Digital Marketer": ["marketing", "social media", "writing"],
    "Business Analyst": ["business", "data", "management"],
    "Teacher": ["teaching", "helping", "explaining"],
    "Accountant": ["finance", "numbers", "tax"],
}

ALIASES = {"js": "javascript", "ml": "machine learning", "stats": "statistics"}


def load_careers(path="careers.json"):
    with open(path) as f:
        return json.load(f)


def has_word(word, text):
    # whole-word match, so "java" does not match "javascript"
    return re.search(rf"(?<!\w){re.escape(word)}(?!\w)", text) is not None


def normalize(text):
    text = text.lower()
    for short, full in ALIASES.items():
        text = re.sub(rf"\b{short}\b", full, text)
    return text


def recommend(profile, careers=None, top=3):
    careers = careers or load_careers()
    profile = normalize(profile)
    results = []
    for name, info in careers.items():
        required = [s.strip() for s in info["skills"].split(",")]
        matched = [s for s in required if has_word(s.lower(), profile)]
        liked = [w for w in INTERESTS.get(name, []) if has_word(w, profile)]
        percent = round(100 * len(matched) / len(required))
        score = percent + 15 * len(liked)
        if score:
            results.append({
                "career": name,
                "score": score,
                "percent": percent,
                "matched": matched,
                "missing": [s for s in required if s not in matched],
                "education": info["education"],
            })
    results.sort(key=lambda r: r["score"], reverse=True)
    return results[:top]


def recommend_text(profile):
    results = recommend(profile)
    if not results:
        return "Tell me more, e.g. 'My skills are Python, SQL and I like data'."
    lines = ["Top careers for you:"]
    for i, r in enumerate(results, 1):
        lines.append(f"{i}. {r['career']} ({r['percent']}% skill match)")
        lines.append(f"   You have: {', '.join(r['matched']) or 'interest only'}")
        lines.append(f"   To learn: {', '.join(r['missing']) or 'nothing'}")
        lines.append(f"   Education: {r['education']}")
    return "\n".join(lines)


if __name__ == "__main__":
    tests = [
        "My skills are Python, SQL, stats and I like data",
        "I know HTML, CSS, JS and Git",
        "I like drawing and design, I use Figma",
        "Excel, accounting and tax",
        "I like pizza",
    ]
    for t in tests:
        print(f"\n> {t}\n{recommend_text(t)}")
