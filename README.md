# Mental Health Chatbot

A simple Flask web app that starts with a short mood assessment and then opens a
chat that replies based on the user's mood and keywords in their messages.

## How it works
1. `/` shows a 6-question mood assessment.
2. `/analyze` scores the answers and classifies the mood as happy, neutral or sad.
3. `/chat/<mood>` is a rule-based chat that replies using keyword matching.

## Run locally
    pip install -r requirements.txt
    python app.py

Then open http://127.0.0.1:5000

## Disclaimer
This is a student project. It uses simple keyword rules, not AI or clinical
methods, and it is not a substitute for professional mental health support.
If you are in distress, please contact a qualified professional or a local helpline.

## Tech
Python, Flask, HTML (Jinja templates)