# AirSense AI 🌱

### AI-Powered Air Quality Prediction & Health Impact Analysis

AirSense AI is a machine learning based web application that predicts the Air Quality Index (AQI) using major air pollutants and provides understandable health-impact information.

The project combines machine learning, environmental data and a Flask web interface to turn pollution measurements into actionable insights.

---

## 🚀 Features

### 1. AQI Prediction

Users can manually enter:

- PM2.5
- PM10
- NO₂
- CO
- SO₂

The trained Random Forest Regression model predicts the AQI.

### 2. City Insights

Users can select a city from the available dataset and analyze its latest available pollutant measurements.

### 3. Health Impact Analysis

Based on the predicted AQI, AirSense AI provides:

- AQI category
- Potential health impact
- Sensitive groups
- Recommended precautions

### 4. Pollutant Visualization

City Insights includes a chart showing the available pollutant measurements.

---

## 🧠 Machine Learning Model

The project uses:

**Random Forest Regressor**

Input features:

```text
PM2.5
PM10
NO₂
CO
SO₂
