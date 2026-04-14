from flask import Flask, render_template, request
import pandas as pd
import random

app = Flask(__name__)

# Load India weather dataset
data = pd.read_csv("static/CSV/weather_data (1).csv")

@app.route('/')
def home():
    return render_template(
        "index.html",
        prediction_text="",
        forecast_data=[]
    )

@app.route('/predict', methods=['POST'])
def predict():
    place = request.form['place']

    # Search city in dataset
    city_data = data[data['city'].str.lower() == place.lower()]

    if city_data.empty:
        return render_template(
            "index.html",
            prediction_text="Place not found in dataset.",
            forecast_data=[]
        )

    # Current Weather
    current = city_data.iloc[0]
    current_temp = current['temp']
    current_humidity = current['humidity']

    prediction_text = (
        f"{place} Current Weather: "
        f"Temperature = {current_temp}°C, "
        f"Humidity = {current_humidity}%"
    )

    # Next 5 Hour Prediction
    forecast_data = []

    temp = current_temp
    humidity = current_humidity

    for i in range(1, 6):
        temp = round(temp - random.uniform(0.2, 1.0), 1)
        humidity = round(humidity + random.uniform(0.5, 2.0), 1)

        forecast_data.append({
            "hour": f"{i} Hour",
            "temp": temp,
            "humidity": humidity
        })

    return render_template(
        "index.html",
        prediction_text=prediction_text,
        forecast_data=forecast_data
    )

@app.errorhandler(404)
def page_not_found(e):
    return render_template("error.html"), 404

if __name__ == "__main__":
    app.run(debug=True)