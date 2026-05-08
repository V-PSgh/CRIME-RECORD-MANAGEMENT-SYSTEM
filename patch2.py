import re

files = [
    r"c:\Users\Administrator\OneDrive\Desktop\Crime Record Management\Crime Record Management\frontend\login.js",
    r"c:\Users\Administrator\OneDrive\Desktop\Crime Record Management\Crime Record Management\frontend\dashboard.js"
]

for filepath in files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace the simplistic `${window.location.protocol}//${window.location.hostname}:5000...`
    # with `(window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname) + ':5000...'`
    
    # Since I used `${window.location.protocol}//${window.location.hostname}:5000`
    
    content = content.replace(
        "${window.location.protocol}//${window.location.hostname}",
        "${window.location.protocol === 'file:' ? 'http://127.0.0.1' : window.location.protocol + '//' + window.location.hostname}"
    )
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print("Patch 2 complete.")
