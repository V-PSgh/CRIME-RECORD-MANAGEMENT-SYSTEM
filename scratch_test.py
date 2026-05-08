import requests

BASE_URL = 'http://127.0.0.1:5000/api'
res = requests.post(f"{BASE_URL}/auth/login", json={"username":"inspector01", "password":"password123"})
token = res.json().get('token')
headers = {'Authorization': f'Bearer {token}'}

print("Testing Suspect Create...")
suspect_data = {
    "first_name": "Test",
    "last_name": "EditingTest",
    "date_of_birth": "1995-10-10",
    "gender": "Male",
    "contact_number": "123",
    "risk_level": "Medium",
    "status": "Wanted"
}
requests.post(f"{BASE_URL}/suspect/create", headers=headers, json=suspect_data)

# Fetch suspects to get the ID
suspects = requests.get(f"{BASE_URL}/suspect/list", headers=headers).json()
last_suspect = suspects[0] # assuming ordered by DESC as in app.py
sus_id = last_suspect['suspect_id']

print(f"Created Suspect ID {sus_id}. Proceeding to edit...")

suspect_data['first_name'] = "EditedName"
r_put = requests.put(f"{BASE_URL}/suspect/update/{sus_id}", headers=headers, json=suspect_data)
print(f"PUT Response: {r_put.status_code} - {r_put.text}")

print("Proceeding to delete...")
r_del = requests.delete(f"{BASE_URL}/suspect/delete/{sus_id}", headers=headers)
print(f"DELETE Response: {r_del.status_code} - {r_del.text}")
