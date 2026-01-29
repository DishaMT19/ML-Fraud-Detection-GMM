import requests

url = "http://127.0.0.1:5000/predict"

data = {
    "features": [
        -1.23, 0.12, -0.55, 1.98, -0.76, 0.33, -0.12, 0.42, -1.09, 0.55,
        -0.34, 0.44, -0.11, 0.71, 0.88, -0.32, 1.22, -0.66, 0.91, -0.20,
        0.03, -0.17, 0.41, 0.22, -0.94, 0.56, -0.12, 0.87,
        120.55
    ]
}

response = requests.post(url, json=data)
print(response.json())
