import requests

print("🌤️ Weather App (Console)")

API_KEY = "your_openweathermap_api_key_here"  # Replace with your API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

city = input("Enter city name: ")

params = {
    'q': city,
    'appid': API_KEY,
    'units': 'metric'
}

try:
    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if response.status_code == 200:
        temperature = data['main']['temp']
        condition = data['weather'][0]['description']
        humidity = data['main']['humidity']

        print(f"\nWeather in {city.title()}:")
        print(f"Temperature: {temperature}°C")
        print(f"Condition: {condition.title()}")
        print(f"Humidity: {humidity}%")
    else:
        print("❌ City not found. Please check the spelling and try again.")
except Exception as e:
    print("❌ An error occurred while fetching weather data:", e)
