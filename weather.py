import random

# Predefined sample data
cities = ["London", "New York", "Paris", "Tokyo", "Delhi", "Sydney"]
weather_conditions = ["Sunny", "Cloudy", "Rainy", "Stormy", "Snowy", "Windy"]

# Ask user for a city
city = input("Enter city name: ")

if city.title() in cities:
    temperature = random.randint(-5, 40)  # Random temp in °C
    humidity = random.randint(20, 90)     # Random humidity %
    condition = random.choice(weather_conditions)

    print(f"\n Weather in {city.title()}:")
    print(f" Temperature: {temperature}°C")
    print(f" Humidity: {humidity}%")
    print(f" Condition: {condition}")
else:
    print("\n City not found in database. Try one of these:")
    print(", ".join(cities))
