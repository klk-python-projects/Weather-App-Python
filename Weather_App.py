import requests
from dotenv import load_dotenv
import os
env_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(env_path)
api_key = os.getenv("API_KEY")
def get_weather():
    try:
        while True:
            city = input("Enter city name :").strip()
            if city == "":
                print("City name cannot be empty.")
            else:
                break
        while True:
            unit = input("Choose temperature unit (C/F) :")
            if unit == "":
                print("Unit choice cannot be empty.")
            elif unit == "c" or "f":
                break
            else :
                print("Invalid choice. Please enter C or F.")
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        data = response.json()
        forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
        forecast_response = requests.get(forecast_url, timeout=20)
        forecast_data = forecast_response.json()
        if response.status_code == 200:
            forecast_list = forecast_data["list"]
            city_name = data["name"]
            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            condition = data["weather"][0]["description"]
            wind_speed = data["wind"]["speed"]*3.6
            if unit == "f":
                temperature = (temperature * 9 / 5) + 32
                unit_symbol = "°F"
            else :
                unit_symbol = "°C"
            
            if "clear" in condition:
                weather_icon = "☀️"
            elif "cloud" in condition:
                weather_icon = "☁️"
            elif "rain" in condition:
                weather_icon = "🌧️"
            elif "snow" in condition:
                weather_icon = "❄️"
            else:
                weather_icon = "🌤️"
            
            print("\n===== Weather report =====")
            print("City :", city_name)
            print("Temperature :", round(temperature, 2), unit_symbol)
            print("Humidity :", humidity, "%")
            print("Condition :", weather_icon, "", condition)
            print("Wind speed :", round(wind_speed, 2), "km/hr")

            print("\n===== 5 Day Weather Forecast =====")
            day_count = 0
            for forecast in forecast_list:
                forecast_time = forecast["dt_txt"]
                if "12:00:00" in forecast_time:
                    forecast_temp = forecast["main"]["temp"]
                    forecast_condition = forecast["weather"][0]["description"]
                    forecast_wind_speed = forecast["wind"]["speed"] * 3.6
                    if unit == "f":
                        forecast_temp = (forecast_temp * 9 / 5) + 32
                    if "clear" in forecast_condition:
                        forecast_icon = "☀️"
                    elif "cloud" in forecast_condition:
                        forecast_icon = "☁️"
                    elif "rain" in forecast_condition:
                        forecast_icon = "🌧️"
                    elif "snow" in forecast_condition:
                        forecast_icon = "❄️"
                    else:
                        forecast_icon = "🌤️"
                    print("\nDate & Time :", forecast_time)
                    print("Temperature :", round(forecast_temp, 2), unit_symbol)
                    print("Condition :", forecast_icon, "", forecast_condition)
                    print("Wind Speed :", round(forecast_wind_speed, 2), "km/hr")
                    day_count += 1
                    if day_count == 5:
                        break
        else :
            print("Invalid city name.")
    except requests.exceptions.ConnectionError:
        print("Internet connection problem.")
    except Exception:
        print("Something went wrong.")
while True :
    get_weather()
    while True:
        again = input("Do you want to check another city ? (yes/no) :").strip().lower()
        if again == "":
            print("Choice cannot be empty.")
        elif again == "yes":
            break
        elif again == "no":
            print("Exit")
            exit()
        else :
            print("Invalid choice. Please enter yes or no.")