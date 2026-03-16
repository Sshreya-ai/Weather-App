import requests

api_key = "YOUR_API_KEY"  # Get it from https://openweathermap.org/api
city = input("Enter city name: ")
url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

response = requests.get(url)
data = response.json()

if data["cod"] == 200:
    main_data = data["main"]
    weather_data = data["weather"][0]
    print(f"City: {city}")
    print(f"Temperature: {main_data['temp']}K")
    print(f"Humidity: {main_data['humidity']}%")
    print(f"Weather: {weather_data['description']}")
else:
    print("City not found!")
