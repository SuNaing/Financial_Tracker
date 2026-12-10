import requests

url = "https://open.er-api.com/v6/latest/USD"

response = requests.get(url, timeout=10)
response.raise_for_status()

data = response.json()

print("API connection successful!")
print("EUR:", data["rates"]["EUR"])
print("GBP:", data["rates"]["GBP"])
print("JPY:", data["rates"]["JPY"])
