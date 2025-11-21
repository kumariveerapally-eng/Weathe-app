# Simple Weather App - Command Line Version
import requests

print("Welcome to the Weather App")

city = input("Enter city name: ")

api_key = "your_api_key_here"
url = "https://api.openweathermap.org/data/2.5/weather?q=" + city + "&appid=" + api_key + "&units=metric"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"]

    print("Temperature:", temp, "°C")
    print("Humidity:", humidity, "%")
    print("Weather Condition:", condition)

else:
    print("City not found. Please check the name again.")