import requests

API_KEY = "cc6cc4d7cfd6728bdd4c8ee1febdc90a"

print("=" * 40)
print("     WEATHER INFORMATION SYSTEM")
print("=" * 40)

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        print("\n" + "=" * 40)
        print("          WEATHER REPORT")
        print("=" * 40)

        print(f"City         : {data['name']}")
        print(f"Country      : {data['sys']['country']}")
        print(f"Temperature  : {data['main']['temp']} °C")
        print(f"Feels Like   : {data['main']['feels_like']} °C")
        print(f"Humidity     : {data['main']['humidity']} %")
        print(f"Pressure     : {data['main']['pressure']} hPa")
        print(f"Wind Speed   : {data['wind']['speed']} m/s")
        print(f"Weather      : {data['weather'][0]['main']}")
        print(f"Description  : {data['weather'][0]['description']}")

        print("=" * 40)

    elif response.status_code == 401:
        print("Invalid API Key or API key not activated yet.")

    elif response.status_code == 404:
        print("City not found.")

    else:
        print("Error:", response.status_code)
        print(response.text)

except requests.exceptions.ConnectionError:
    print("No Internet Connection.")

except Exception as e:
    print("Error:", e)
