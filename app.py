from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# -----------------------------
# LOAD TRAINED ML MODEL
# -----------------------------
with open("model.pkl", "rb") as file:
    model = pickle.load(file)


# -----------------------------
# LOAD DATASETS
# -----------------------------
df = pd.read_csv("city_day.csv")
health_df = pd.read_csv("health_impact.csv")

df.columns = df.columns.str.strip()
health_df.columns = health_df.columns.str.strip()

cities = sorted(df["City"].dropna().unique())


# -----------------------------
# AQI CATEGORY
# -----------------------------
def get_aqi_category(aqi):

    if aqi <= 50:
        return "GOOD"

    elif aqi <= 100:
        return "SATISFACTORY"

    elif aqi <= 200:
        return "MODERATE"

    elif aqi <= 300:
        return "POOR"

    elif aqi <= 400:
        return "VERY POOR"

    else:
        return "SEVERE"


# -----------------------------
# HEALTH INFORMATION
# -----------------------------
def get_health_information(aqi):

    health_row = health_df[
        (health_df["AQI_Min"] <= aqi) &
        (health_df["AQI_Max"] >= aqi)
    ]

    if health_row.empty:
        return {
            "category": "UNKNOWN",
            "health_impact": "Health information is not available for this AQI range.",
            "sensitive_groups": "Not specified",
            "precaution": "Follow local air-quality advisories."
        }

    health_row = health_row.iloc[0]

    return {
        "category": health_row["Category"],
        "health_impact": health_row["Health_Impact"],
        "sensitive_groups": health_row["Sensitive_Groups"],
        "precaution": health_row["Precaution"]
    }


# -----------------------------
# HOME PAGE
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -----------------------------
# MANUAL ANALYSIS
# -----------------------------
@app.route("/manual", methods=["GET", "POST"])
def manual():

    prediction = None
    health_info = None

    if request.method == "POST":

        pm25 = float(request.form["pm25"])
        pm10 = float(request.form["pm10"])
        no2 = float(request.form["no2"])
        co = float(request.form["co"])
        so2 = float(request.form["so2"])

        features = [[
            pm25,
            pm10,
            no2,
            co,
            so2
        ]]

        prediction = model.predict(features)[0]
        prediction = round(prediction, 2)

        health_info = get_health_information(prediction)

    return render_template(
        "manual.html",
        prediction=prediction,
        health_info=health_info
    )


# -----------------------------
# CITY INSIGHTS
# -----------------------------
@app.route("/city", methods=["GET", "POST"])
def city():

    city_result = None
    selected_city = None

    if request.method == "POST":

        selected_city = request.form["city"]

        city_data = df[
            df["City"] == selected_city
        ].copy()

        if not city_data.empty:

            # Sort by date and use latest record
            city_data = city_data.sort_values("Date").iloc[-1]

            pm25 = city_data["PM2.5"]
            pm10 = city_data["PM10"]
            no2 = city_data["NO2"]
            co = city_data["CO"]
            so2 = city_data["SO2"]

            # Check missing values
            if (
                pd.notna(pm25)
                and pd.notna(pm10)
                and pd.notna(no2)
                and pd.notna(co)
                and pd.notna(so2)
            ):

                features = [[
                    pm25,
                    pm10,
                    no2,
                    co,
                    so2
                ]]

                predicted_aqi = model.predict(features)[0]
                predicted_aqi = round(predicted_aqi, 2)

                health_info = get_health_information(
                    predicted_aqi
                )

                city_result = {
                    "aqi": predicted_aqi,

                    "category":
                        health_info["category"],

                    "health_impact":
                        health_info["health_impact"],

                    "sensitive_groups":
                        health_info["sensitive_groups"],

                    "precaution":
                        health_info["precaution"],

                    "pm25": round(pm25, 2),
                    "pm10": round(pm10, 2),
                    "no2": round(no2, 2),
                    "co": round(co, 2),
                    "so2": round(so2, 2)
                }

    return render_template(
        "city.html",
        cities=cities,
        selected_city=selected_city,
        city_result=city_result
    )


# -----------------------------
# RUN FLASK
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)