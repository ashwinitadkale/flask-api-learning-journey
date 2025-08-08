import requests  # Library to make HTTP requests

url = "https://api.adviceslip.com/advice"  # API endpoint

response = requests.get(url)  # Send a GET request

data = response.json()  # Convert response to JSON (dictionary)
advice = data["slip"]["advice"]

print("🐱 Get advice ", advice)  # Print one field
