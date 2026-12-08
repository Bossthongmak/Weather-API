# %%

# for REST countries API Dashboard, visit https://restcountries.com/dashboard

# %%
import json
import requests
import os
from dotenv import load_dotenv

load_dotenv()  # Loads variables from .env
api_key = os.getenv("MY_API_KEY")

response = requests.get(
  'https://api.restcountries.com/countries/v5?q=canada',
  headers={'Authorization': f'Bearer {api_key}'}
)
data = response.json()

print(type(data))


# %%
i = 0
for key in data["data"]["objects"][0]:
    print(key)
    i += 1

print(f"Total keys: {i}")    

# %%
with open("weather_data.json", "w") as file:
    json.dump(data, file, indent=4)
# %%
response = requests.get(
  'https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/London,UK?unitGroup=metric')
data2 = response.json()

for key in data2:
    print(key)
# %%
with open("weather_data.json_2", "w") as file:
    json.dump(data2, file, indent=4)
# %%
