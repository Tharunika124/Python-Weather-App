import requests

# Open-Meteo API URLs
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

# Weather condition descriptions
WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snowfall",
    73: "Moderate snowfall",
    75: "Heavy snowfall",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with hail",
    99: "Thunderstorm with heavy hail"
}


def get_city_coordinates(city):
    """Find the geographical coordinates of a city."""

    response = requests.get(
        GEOCODING_URL,
        params={
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        },
        timeout=15
    )

    response.raise_for_status()
    data = response.json()

    results = data.get("results")

    if not results:
        return None

    return results[0]


def get_weather(latitude, longitude):
    """Retrieve current weather information."""

    response = requests.get(
        WEATHER_URL,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "apparent_temperature,"
                "precipitation,"
                "weather_code,"
                "wind_speed_10m"
            ),
            "timezone": "auto"
        },
        timeout=15
    )

    response.raise_for_status()
    return response.json()


def display_weather(location, weather_data):
    """Display weather details in the terminal."""

    current = weather_data.get("current", {})

    if not current:
        print("Weather information is unavailable.")
        return

    weather_code = current.get("weather_code")
    condition = WEATHER_CODES.get(
        weather_code, "Unknown weather condition"
    )

    print("\n========== CURRENT WEATHER ==========")
    print("City:", location.get("name", "Unknown"))
    print("Region:", location.get("admin1", "Not available"))
    print("Country:", location.get("country", "Not available"))
    print("Date and Time:", current.get("time", "Not available"))
    print("-------------------------------------")
    print("Condition:", condition)
    print("Temperature:", current.get("temperature_2m"), "°C")
    print("Feels Like:", current.get("apparent_temperature"), "°C")
    print("Humidity:", current.get("relative_humidity_2m"), "%")
    print("Wind Speed:", current.get("wind_speed_10m"), "km/h")
    print("Precipitation:", current.get("precipitation"), "mm")
    print("=====================================")


def search_weather():
    """Ask for a city and display its current weather."""

    city = input("\nEnter city name: ").strip()

    if not city:
        print("City name cannot be empty.")
        return

    try:
        print("\nSearching for city...")

        location = get_city_coordinates(city)

        if location is None:
            print("City not found. Please check the spelling.")
            return

        print("Fetching weather information...")

        weather_data = get_weather(
            location["latitude"],
            location["longitude"]
        )

        display_weather(location, weather_data)

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        print("Internet connection unavailable. Check your connection.")

    except requests.exceptions.HTTPError as error:
        print("Weather service error:", error)

    except requests.exceptions.RequestException as error:
        print("Unable to retrieve weather information:", error)

    except (KeyError, TypeError, ValueError):
        print("Received unexpected weather data. Please try again.")


def main():
    print("\n========== WEATHER APP ==========")

    while True:
        print("\n1. Check Weather")
        print("2. Exit")

        choice = input("\nEnter your choice (1-2): ").strip()

        if choice == "1":
            search_weather()

        elif choice == "2":
            print("\nThank you for using Weather App!")
            break

        else:
            print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()