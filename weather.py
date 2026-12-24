from dotenv import load_dotenv
from pprint import pprint
import os
import requests

load_dotenv()
API_KEY = os.getenv("API_KEY")


def get_current_weather(city="Jamesburg"):
    request_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=imperial"
    weather_data = requests.get(request_url).json()

    return weather_data


if __name__ == "__main__":
    print("\n\n\n*** Get Weather Conditions ***")
    city = input("\n Please enter a city name: ")

    # Check for empty strings or string with empty spaces
    if not bool(city.strip()):
        city = "Jamesburg"

    weather_data = get_current_weather(city)

    print("\n")
    pprint(weather_data)
