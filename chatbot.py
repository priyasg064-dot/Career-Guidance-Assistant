import json
from test_intent import predict
from recommender import recommend_text
from insights import insight_reply
from bonus import bonus_reply

# name: (skills, education)
data = {
    "Data Scientist": ("Python, statistics, SQL, machine learning", "Degree in CS, maths or similar"),
    "Web Developer": ("HTML, CSS, JavaScript, Git", "Degree, diploma or strong portfolio"),
    "App Developer": ("Java, Kotlin, Flutter, Git", "Degree, diploma or strong portfolio"),
    "UI/UX Designer": ("Figma, design, research, prototyping", "Design degree or course with portfolio"),
    "Cybersecurity Analyst": ("networking, Linux, security, Python", "CS/IT degree or certifications"),
    "Cloud Engineer": ("cloud, Linux, networking, Docker", "CS/IT degree or cloud certifications"),
    "Digital Marketer": ("SEO, content, social media, analytics", "Any degree or marketing course"),
    "Business Analyst": ("Excel, SQL, communication, analysis", "Business, IT or similar degree"),
    "Teacher": ("communication, teaching, subject knowledge", "Degree plus teaching qualification"),
    "Accountant": ("accounting, Excel, tax, attention to detail", "Commerce degree or accounting qualification"),
}
with open("careers.json", "w") as f:
    json.dump({n: {"skills": s, "education": e} for n, (s, e) in data.items()}, f, indent=2)

last_career = None  # remembers the career we are talking about

def reply(text):
    global last_career
    if text.lower().startswith(("my skills", "i know", "i like")):
        return recommend_text(text)

    for name in data:
        if name.lower() in text.lower():
            last_career = name

    answer = bonus_reply(text, last_career) or insight_reply(text, last_career)
    if answer:
        return answer

    intent = predict(text)
    if intent == "fallback" and last_career and last_career.lower() in text.lower():
        intent = "career_details"

    if intent == "greet":
        return "Hello! Ask me about any career."
    if intent == "goodbye":
        return "Goodbye and all the best!"
    if intent == "recommend":
        return "Careers I know: " + ", ".join(data) + ". Which one interests you?"
    if intent == "interview_tips":
        return "Research the company, revise your basics, practise your introduction and prepare one project to explain."
    if intent == "fallback":
        return "Sorry, I didn't understand. Try: skills for web developer"
    if not last_career:
        return "Which career? For example: Data Scientist"

    skills, education = data[last_career]
    if intent == "salary_info":
        return f"Salary details for {last_career} will be added soon."
    if intent == "skills":
        return f"{last_career} skills: {skills}. Education: {education}."
    return f"{last_career}: needs {skills}. Education: {education}."

if __name__ == "__main__":
    print("Career Bot: Hi! (type q to stop)")
    while True:
        question = input("You: ")
        if question == "q":
            break
        print("Bot:", reply(question))
