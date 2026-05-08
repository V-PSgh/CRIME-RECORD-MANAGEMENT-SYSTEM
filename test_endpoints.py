import requests
import json
import sys

BASE_URL = 'http://127.0.0.1:5000/api'

def run_tests():
    print("Testing Login...")
    res = requests.post(f"{BASE_URL}/auth/login", json={"username":"inspector01", "password":"password123"})
    if res.status_code != 200:
        print(f"Login failed: {res.text}")
        return
    token = res.json().get('token')
    headers = {'Authorization': f'Bearer {token}'}
    print("Login successful.")
    
    endpoints = [
        ('/dashboard/stats', 'GET', None),
        ('/fir/list', 'GET', None),
        ('/suspect/list', 'GET', None),
        ('/victim/list', 'GET', None),
        ('/officer/list', 'GET', None),
        ('/case-status/list', 'GET', None),
        ('/analytics/crime-distribution', 'GET', None),
        ('/prediction/run', 'POST', None)
    ]
    
    for ep, method, data in endpoints:
        print(f"Testing {method} {ep}...")
        try:
            if method == 'GET':
                r = requests.get(f"{BASE_URL}{ep}", headers=headers)
            else:
                r = requests.post(f"{BASE_URL}{ep}", headers=headers, json=data)
            
            if r.status_code not in [200, 201]:
                print(f"FAILED {ep}: {r.status_code} - {r.text}")
            else:
                print(f"SUCCESS {ep}")
                print(f"Sample response: {str(r.json())[:200]}...")
        except Exception as e:
            print(f"ERROR {ep}: {str(e)}")

if __name__ == "__main__":
    run_tests()
