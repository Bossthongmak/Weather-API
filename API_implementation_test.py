#rc_live_14e21b3918364884be223657026dec09
# %%

print("yo")
print("yoyo")

# %%
import json
import requests

response = requests.get(
  'https://api.restcountries.com/countries/v5?q=canada',
  headers={'Authorization': 'Bearer rc_live_14e21b3918364884be223657026dec09'}
)
data = response.json()

print(type(data))
# %%
print(data)

for key in data:
    print(key)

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
    json.dump(data, file, indent=4)
# %%
