
import re

# Approximate India salaries in LPA, rounded from 2026 online salary guides.
# Actual pay varies by city, company and skills. Teacher figures and the
# outlook/trend text are rough estimates.
# career: (fresher, mid-level, outlook, trend)
INSIGHTS = {
    "Data Scientist": ("5-8", "15-28", "High", "AI and GenAI skills are increasingly expected"),
    "Web Developer": ("3-6", "8-18", "Medium", "AI coding tools are raising the bar; full-stack skills help"),
    "App Developer": ("4-8", "10-22", "Medium", "Cross-platform tools like Flutter are popular"),
    "UI/UX Designer": ("3-5", "10-18", "Medium", "Product thinking and user research matter more"),
    "Cybersecurity Analyst": ("4-8", "12-22", "High", "More online threats mean more demand"),
    "Cloud Engineer": ("5-9", "12-25", "High", "DevOps, containers and AI workloads are growing"),
    "Digital Marketer": ("2.5-5", "5-10", "Medium", "Data-driven and AI-assisted marketing is growing"),
    "Business Analyst": ("5-9", "10-20", "Medium", "SQL and dashboard skills stand out"),
    "Teacher": ("2.5-5", "4-9", "Steady", "Online and blended teaching are common"),
    "Accountant": ("2.5-5", "5-10", "Steady", "Automation is shifting work towards analysis"),
}

TOPICS = {
    "salary": r"\b(salary|salaries|pay|package|earn)\b",
    "trend": r"\b(trends?|industry|market|demand)\b",
    "growth": r"\b(growth|future|scope|outlook)\b",
}


def insight_reply(text, career=None):
    """Return an answer for salary/trend/growth questions, else None."""
    text = text.lower()
    wanted = [t for t, pattern in TOPICS.items() if re.search(pattern, text)]
    if not wanted:
        return None
    if career not in INSIGHTS:
        return "Which career do you mean? For example: 'salary of Data Scientist'."
    fresher, mid, outlook, trend = INSIGHTS[career]
    lines = [f"{career}:"]
    if "salary" in wanted:
        lines.append(f"Salary (India, approx.): fresher Rs {fresher} LPA, mid-level Rs {mid} LPA")
    if "trend" in wanted:
        lines.append(f"Trend: {trend}")
    if "growth" in wanted:
        lines.append(f"Growth outlook: {outlook}")
    lines.append("You can also ask about salary, trends or growth.")
    return "\n".join(lines)


if __name__ == "__main__":
    for q, c in [("what is the salary?", "Data Scientist"),
                 ("future scope and trends", "Web Developer"),
                 ("salary please", None),
                 ("hello", None)]:
        print(f"\n> {q}\n{insight_reply(q, c)}")
