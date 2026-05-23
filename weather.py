import requests

# API Key
api_key = "25356bdcd6298e654c929097bd5353f2"

# City Name
city = input("Enter city name: ")

# Weather API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

# Request bhejna
response = requests.get(url)

# JSON data lena
data = response.json()
print(data)

# Check city valid hai ya nahi
if data["cod"] == 200:

    # Weather details
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["main"]

    # Output
    print("\n------ WEATHER REPORT ------")
    print(f"City: {city}")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {condition}")

else:
    print("City not found!")