# Fitness Calorie Predictor

Predict calories burned from a workout using **duration (min)** and **average heart rate (bpm)** with a lightweight linear regression model, wrapped in a clean Streamlit app.

> **Status:** Local app working ✅ · Streamlit Cloud deployment pending (link will be added later)

---

## Overview

* **Goal:** Instant calorie estimate from two easy inputs.
* **Model:** `LinearRegression` trained on workout data (2 features: `duration`, `avg_hr`).
* **Stack:** Python · pandas · scikit-learn · Streamlit · matplotlib

Dataset: derived from personal Apple Health exports, cleaned and aggregated for modeling.

---

## Project Structure

```text
.
├── app.py                  # Streamlit app (loads calorie_model.pkl)
├── calorie_model.pkl       # 2-feature trained model (joblib)
├── notebooks/
│   └── training.ipynb      # EDA + model training + joblib dump
├── data/                  
│   └── sample.csv
└── models/                 
    └── 

---

## Run Locally

1. **Install deps**

   ```bash
   pip install -r requirements.txt
   ```
2. **Run the app**

   ```bash
   streamlit run app.py
   ```
3. Open the URL it prints (usually `http://localhost:8501`).

---

## How It Works

* Inputs → `duration` (minutes), `avg_hr` (bpm)
* Features packed as `[[duration, avg_hr]]` → predict with `LinearRegression`
* App also renders a chart showing how predicted calories change across HR values for the chosen duration, with a marker for your input HR.


## Connect

* LinkedIn: <ahttps://www.linkedin.com/in/abdirahman-kayo-abdi/>
