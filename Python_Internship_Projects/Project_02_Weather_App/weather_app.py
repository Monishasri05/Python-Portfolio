import urllib.request
import json

def get_weather():

    city = input("Enter city name: ")

    try:

        url = "https://geocoding-api.open-meteo.com/v1/search?name=" + city + "&count=1"

        response = urllib.request.urlopen(url)

        data = json.loads(response.read())

        if "results" not in data:
            print("City not found!")
            return

        latitude = data["results"][0]["latitude"]
        longitude = data["results"][0]["longitude"]

        weather_url = (
            "https://api.open-meteo.com/v1/forecast"
            "?latitude=" + str(latitude) +
            "&longitude=" + str(longitude) +
            "&current=temperature_2m,relative_humidity_2m,"
            "wind_speed_10m,weather_code"
        )

        response = urllib.request.urlopen(weather_url)

        weather = json.loads(response.read())

        current = weather["current"]

        print("\n------ WEATHER REPORT ------")

        print("City:", city)

        print("Temperature:",
              current["temperature_2m"], "°C")

        print("Humidity:",
              current["relative_humidity_2m"], "%")

        print("Wind Speed:",
              current["wind_speed_10m"], "km/h")

        print("Weather Code:",
              current["weather_code"])

    except Exception:
        print("Unable to get weather information.")


get_weather()
