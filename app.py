from flask import Flask, render_template, request
import requests
import pyttsx3
import threading

app = Flask(__name__)

# Initialize TTS engine once
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 175)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def speak_async(text):
    threading.Thread(target=speak, args=(text,)).start()

API_KEY = "dc3e87ab00b3649373297c95703fd97d"

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None

    if request.method == "POST":
        city = request.form.get("city")

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if data.get("cod") == 200:
            weather_data = {
                "city": city,
                "temp": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "weather": data["weather"][0]["description"]
            }

            speak_async(

                f"Temperature is {weather_data['temp']} degree celsius. "
                f"Humidity is {weather_data['humidity']} percent."
                f"The weather in {city} is {weather_data['weather']}. "

            )
        else:
            speak_async("City not found")

    return render_template("index.html", weather_data=weather_data)

if __name__ == "__main__":
    app.run(debug=True)
