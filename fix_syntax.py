import os
import re

files = [
    r"c:\Users\Administrator\OneDrive\Desktop\Crime Record Management\Crime Record Management\frontend\login.js",
    r"c:\Users\Administrator\OneDrive\Desktop\Crime Record Management\Crime Record Management\frontend\dashboard.js"
]

for filepath in files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Let's fix the broken syntax.
    # The broken string looks like:
    # window.location.protocol + '//' + window.location.hostname + ':5000'/api/dashboard/stats'
    # Wait, the template literals were replaced too:
    # `${window.location.protocol}//${window.location.hostname}:5000/api/suspect/delete/${recordId}` -> this one should be completely fine because it was substituted inside a backtick string correctly!
    # Wait, let's verify if the backtick one is fine.
    # Original: `http://127.0.0.1:5000/api/suspect/delete/${recordId}`
    # Replaced: `${window.location.protocol}//${window.location.hostname}:5000/api/suspect/delete/${recordId}` -> This is perfectly valid!
    
    # What about the single quotes one?
    # Original: 'http://127.0.0.1:5000/api/dashboard/stats'
    # Replaced: window.location.protocol + '//' + window.location.hostname + ':5000'/api/dashboard/stats'
    # We want it to be: `${window.location.protocol}//${window.location.hostname}:5000/api/dashboard/stats`
    
    # To fix it, we can use regex to find:
    # window\.location\.protocol \+ '\/\/' \+ window\.location\.hostname \+ ':5000'([a-zA-Z0-9_/`-]+)'
    
    content = re.sub(
        r"window\.location\.protocol \+ '\/\/' \+ window\.location\.hostname \+ ':5000'([^']*)'",
        r"`${window.location.protocol}//${window.location.hostname}:5000\1`",
        content
    )
    
    # Also I need to ensure ANY remaining 'http://127.0.0.1:5000/api...' are caught
    content = re.sub(
        r"'http://127\.0\.0\.1:5000([^']*)'",
        r"`${window.location.protocol}//${window.location.hostname}:5000\1`",
        content
    )
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print("Syntax fix complete.")
