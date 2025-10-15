import requests


def get_weather_forecast(days: int = 3) -> dict:
    """
    Fetches the weather forecast for Montreal, Canada over a specified number of days.

    Args:
        days (int, optional): Number of days to forecast. Defaults to 3.

    Returns:
        dict: A dictionary containing daily weather data such as maximum and minimum temperatures and precipitation.

    Raises:
        requests.exceptions.RequestException: If the HTTP request to the weather API fails.
        ValueError: If the response cannot be decoded as JSON.
    """
    latitude = 45.5017
    longitude = -73.5673
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}&longitude={longitude}"
        f"&daily=temperature_2m_max,temperature_2m_min,precipitation_sum"
        f"&forecast_days={days}&timezone=auto"
    )
    response = requests.get(url)
    data = response.json()
    return data.get("daily", {})
