import sys

with open('frontend/dashboard.js', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace("'/api/", "'http://127.0.0.1:5000/api/")
text = text.replace("``/api/", "`http://127.0.0.1:5000/api/")
text = text.replace("`/api/", "`http://127.0.0.1:5000/api/")

with open('frontend/dashboard.js', 'w', encoding='utf-8') as f:
    f.write(text)
