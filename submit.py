import requests

# Read the contents of core.py
with open('hb_sample.py', 'r', encoding='utf-8') as file:
    core_py_content = file.read()

# Define the URL and headers
url = 'http://<your-vps-ip>:10001/score?reset=false'
headers = {
    'accept': 'application/json',
    'Content-Type': 'application/json'
}
# Define the payload
payload = {
    "miner_input": {
        "random_val": "a1b2c3d4e5f6g7h8"
    },
    "miner_output": {
        "bot_py": core_py_content,
        "system_deps": None,
        "pip_requirements": [
            "pydantic[email,timezone]>=2.0.0,<3.0.0",
            "selenium>=4.16.0,<5.0.0",
            "pytweening>=1.0.5,<2.0.0",
            "dataclasses==0.6",
            "scipy==1.15.1",
            "cryptography==43.0.3"
        ]
    }
}

# Send the POST request
response = requests.post(url, headers=headers, json=payload)

# Print the response
print(response.text)