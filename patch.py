import os

files = [
    r"c:\Users\Administrator\OneDrive\Desktop\Crime Record Management\Crime Record Management\frontend\login.js",
    r"c:\Users\Administrator\OneDrive\Desktop\Crime Record Management\Crime Record Management\frontend\dashboard.js"
]

for filepath in files:
    with open(filepath, 'r') as f:
        content = f.read()
    
    # Replace the hardcoded host with a dynamic one that matches the frontend
    content = content.replace("'http://127.0.0.1:5000", "window.location.protocol + '//' + window.location.hostname + ':5000'")
    content = content.replace("`http://127.0.0.1:5000", "`${window.location.protocol}//${window.location.hostname}:5000")
    
    with open(filepath, 'w') as f:
        f.write(content)

print("Patch complete.")
