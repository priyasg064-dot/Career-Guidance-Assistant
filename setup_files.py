import json

intents = {
 "greet": "hi|hello|hey|hi there|good morning|good evening|how are you|namaste",
 "career_details": "tell me about this career|what is a web developer|explain this job|what does an accountant do|career details|what work do they do|describe the job|information about this role",
 "recommend": "suggest a career for me|which career is best for me|recommend a job|help me choose a career|what should I become|I like coding what can I do|career advice|which job suits my skills",
 "skills": "what skills are needed|skills for this job|what should I learn|how to become a cloud engineer|what qualification is needed|what course should I do|education needed|which tools should I know",
 "salary_info": "what is the salary|salary of data scientist|how much does it pay|how much do they earn|average package|income of an accountant|starting salary for freshers|what is the ctc",
 "interview_tips": "interview tips|how to prepare for an interview|common interview questions|help me with my interview|tips to crack the interview|what will they ask in the interview|HR round questions|technical round tips",
 "goodbye": "bye|goodbye|see you|thanks bye|exit|I am done|good night|no more questions",
}
careers = [
 "Data Scientist", "Web Developer", "App Developer", "UI/UX Designer",
 "Cybersecurity Analyst", "Cloud Engineer", "Digital Marketer",
 "Business Analyst", "Teacher", "Accountant",
]
preprocess = '''from nltk.tokenize import wordpunct_tokenize

def clean(text):
    # lowercase -> tokenize -> remove punctuation -> plural to singular
    words = [w for w in wordpunct_tokenize(text.lower()) if w.isalnum()]
    return " ".join(w[:-1] if len(w) > 3 and w.endswith("s")
                    and not w.endswith("ss") else w for w in words)
'''

with open("intents.json", "w") as f:
    json.dump({k: v.split("|") for k, v in intents.items()}, f, indent=2)
with open("preprocess.py", "w") as f:
    f.write(preprocess)

# Keep careers.json if you already have it
try:
    open("careers.json").close()
except FileNotFoundError:
    with open("careers.json", "w") as f:
        json.dump({name: {} for name in careers}, f, indent=2)

print("Files created!")