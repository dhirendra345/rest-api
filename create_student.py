import requests
import json

url = 'http://127.0.0.1:8000/api/students/'

student_data = {
    'name': 'Rahul Gupta',
    'age': 22,
    'course': 'CSE'
}

response = requests.post(url, json=student_data)

print("Status Code:", response.status_code)
print("Response:")
print(json.dumps(response.json(), indent=2))

if response.status_code == 201:
    print("\nStudent created successfully!")
else:
    print("\nError creating student")
