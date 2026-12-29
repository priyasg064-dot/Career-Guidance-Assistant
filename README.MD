# Career Guidance Chatbot

A command-line Python chatbot for career questions.

## Features
- Career details, with memory of the last career mentioned
- Recommendations from your skills and interests
- Approximate India salaries, trends and growth outlook
- Interview tips and example employers

## Setup (Windows)
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python chatbot.py
```
Type `q` to stop.

## Try these
- `I know Python and SQL`
- `salary of Data Scientist`
- `interview tips for Teacher`
- `which companies hire?`

## Files
| File | Purpose |
|---|---|
| chatbot.py | Main program |
| preprocess.py, test_intent.py | Text preprocessing and intent prediction |
| recommender.py | Skill matching |
| insights.py | Salary, trends, growth |
| bonus.py | Interview tips, company research |
| intents.json, careers.json | Data |

## Note
Salary, trend and outlook information is approximate.
