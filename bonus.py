import re

# career: (interview tip, example companies in India)
BONUS = {
    "Data Scientist": ("Explain one ML project: data, model, result. Revise statistics and SQL.", "TCS, Fractal, Flipkart"),
    "Web Developer": ("Show a live project and GitHub. Revise JavaScript basics.", "Infosys, Zoho, Freshworks"),
    "App Developer": ("Demo an app you built. Revise app lifecycle and APIs.", "Swiggy, PhonePe, Zoho"),
    "UI/UX Designer": ("Walk through a portfolio case study: problem, research, design.", "Flipkart, Razorpay, TCS"),
    "Cybersecurity Analyst": ("Revise networking and common attacks. Mention labs you practised.", "Wipro, Quick Heal, Deloitte"),
    "Cloud Engineer": ("Revise Linux, networking and Docker. Describe a deployment you did.", "Infosys, HCLTech, Accenture"),
    "Digital Marketer": ("Bring campaign or SEO examples with numbers.", "Dentsu, Nykaa, Zomato"),
    "Business Analyst": ("Practise a case question. Revise Excel and SQL.", "Deloitte, Accenture, Amazon"),
    "Teacher": ("Prepare a 10-minute demo lesson.", "local schools, colleges, ed-tech firms"),
    "Accountant": ("Revise journal entries, GST and Excel formulas.", "Deloitte, EY, KPMG"),
}

CHECKLIST = ("To research a company: read its website and careers page, "
             "check recent news, read the job description, and prepare one question to ask.")


def bonus_reply(text, career=None):
    """Return an answer for empty input, interview or company questions, else None."""
    text = text.strip().lower()
    if not text:
        return "Please type a question, e.g. 'interview tips for Data Scientist'."
    interview = re.search(r"\binterviews?\b", text)
    company = re.search(r"\b(company|companies)\b", text)
    if not (interview or company):
        return None
    if career not in BONUS:
        return "Which career do you mean? For example: 'interview tips for Teacher'."
    tip, companies = BONUS[career]
    lines = [f"{career}:"]
    if interview:
        lines.append(f"Interview tip: {tip}")
    if company:
        lines.append(f"Example employers: {companies}")
        lines.append(CHECKLIST)
    return "\n".join(lines)


if __name__ == "__main__":
    for q, c in [("", None), ("interview tips", "Teacher"),
                 ("which companies hire?", "Web Developer"),
                 ("interview", None), ("hello", None)]:
        print(f"\n> {q!r}\n{bonus_reply(q, c)}")
