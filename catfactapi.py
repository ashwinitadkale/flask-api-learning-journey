import requests

# API endpoint
url = "https://catfact.ninja/fact"

# Make GET request
response = requests.get(url)

# Convert response to JSON
data = response.json()

# Print the cat fact
print("🐱 Cat Fact:", data['fact'])
