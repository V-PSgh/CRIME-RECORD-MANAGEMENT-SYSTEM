import requests

BASE_URL = 'http://127.0.0.1:5000/api'
try:
    res = requests.post(f"{BASE_URL}/auth/login", json={"username":"inspector01", "password":"password123"})
    token = res.json().get('token')
    headers = {'Authorization': f'Bearer {token}'}

    firs = requests.get(f"{BASE_URL}/fir/list", headers=headers)
    print(firs.status_code)
    try:
        print(firs.json())
    except:
        print(firs.text)
except Exception as e:
    print(str(e))
