print("hello world")
import requests

response = requests.get ("https://api.github.com");
print(response.status_code)

import pandas
longs = 10.56
lat = 22.98
data = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={longs}&longitude={lat}")
type(data.json())

responsed = data.json()

print(responsed["latitude"])