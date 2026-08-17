import requests
import pathlib
import json
# response=requests.get("https://geocoding-api.open-meteo.com/v1/search?name=iran&count=100&language=en&format=json")
# data=response.json()

print("===== WEATHER APP =====")
user_city=input("Enter city  name: ")
coordinates=requests.get(f'https://geocoding-api.open-meteo.com/v1/search?name={user_city}&count=100&language=en&format=json')

try:

  result={
    'name': coordinates.json()['results'][0]['name'],
    'latitude': str(coordinates.json()['results'][0]['latitude']),
    'longitude': str(coordinates.json()['results'][0]['longitude'])
   }
except KeyError:
  print('key does not exist')
except IndexError :
  print('City not')

else:
  
 information=requests.get(f'https://api.open-meteo.com/v1/forecast?latitude={result["latitude"]}&longitude={result["longitude"]}&current_weather=true')
 weather=information.json()
 weather_info=json.dumps(weather)
 pathlib.Path('projects\\weather.json').write_text(weather_info)
 print(f'weather imforamtion:\n{weather}')
 
 print(f"name: {user_city}\ntemperature : {weather['current_weather']['temperature']}\nwindspeed: {weather['current_weather']['windspeed']}\nwinddirection :{weather['current_weather']['winddirection']}\nweathercode: {weather['current_weather']['weathercode']}\ntime: {weather['current_weather']['time']}")