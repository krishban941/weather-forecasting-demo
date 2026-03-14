import requests
import pyttsx3
engine=pyttsx3.init()
voices=engine.getProperty('voices')
engine.setProperty('voice','hindi')
engine.setProperty('voice',voices[1].id)
engine.setProperty('rate',200)
def speak(text):

    engine.say(text)
    engine.runAndWait()


API_KEY = "dc3e87ab00b3649373297c95703fd97d"
city = input("Enter city name: ").strip()

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

if data["cod"] == 200:
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"]

    print(f"\nWeather in {city}:")
    print(f"Temperature: {temp}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {weather}")
   # speak(f"Weather in {city} is {weather}")


    speak(f"Temperature in{city} is{temp}degree celsius and Humidity in{city} is{humidity} percent and Wind is{weather}.")
    #speak(f"Humidity in{city} is{humidity}")
else:
    print("City not found ❌")
    speak(f"city not found ")
