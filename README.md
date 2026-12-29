# 🌎 Climate Risk Analyzer

An interactive web dashboard that analyzes and predicts **climate and business risk** across manufacturing facilities, combining data analysis, visualization, and a live machine learning model in one app.

Built with **Python**, **Streamlit**, **scikit-learn**, and **Plotly**.

---

## 🔎 What This Project Does

Manufacturing facilities face growing risk from heat, poor air quality, and climate-related downtime, but many companies still assess this risk informally.

This project turns that into a structured, quantitative system:

- Tracks 12 facilities across climate, air-quality, and operational data over 24 months
- Calculates a composite **Risk Score (0–100)** for every facility from temperature, air quality, and downtime
- Trains a **Random Forest classifier** to predict a facility's risk category (Low / Medium / High)
- Presents everything in an interactive, filterable dashboard

---

## ✨ Features

| Page | What You Can Do |
|---|---|
| 🏠 **Home** | See portfolio-wide metrics and a risk ranking chart |
| 📊 **Facility Data** | Filter the dataset by facility or risk level, and download it as CSV |
| 📈 **Trends & Insights** | Compare facilities over time; explore relationships between any two variables |
| 🤖 **Risk Predictor** | Move sliders to describe a facility and get a **live ML prediction**, with model confidence shown as a chart |

---

## 🖥️ Run It Yourself

**1. Clone this repository:**
```bash
git clone https://github.com/KhushiMahato/climate-risk-analyzer.git
cd climate-risk-analyzer
```

**2. Install the required packages:**
```bash
pip install -r requirements.txt
```

**3. Launch the app:**
```bash
streamlit run Home.py
```

Your browser will open at `http://localhost:8501`.

---

## 🧠 How the Model Works

`train_model.py` trains a `RandomForestClassifier` on temperature, humidity, rainfall, air quality index, and downtime to predict a Low / Medium / High risk category. The trained model is saved to `models/risk_model.pkl` and loaded by the app, so nothing is retrained while the app runs.

To retrain it yourself:
```bash
python train_model.py
```

---

## 📁 Project Structure

```
climate-risk-analyzer/
├── Home.py                          # Main dashboard page
├── style.py                         # All colors, theming, and layout settings
├── data_generator.py                # Generates the facility dataset
├── train_model.py                   # Trains and saves the ML model
├── requirements.txt
├── models/
│   └── risk_model.pkl               # Pre-trained model
└── pages/
    ├── 1_📊_Facility_Data.py
    ├── 2_📈_Trends_and_Insights.py
    └── 3_🤖_Risk_Predictor.py
```

Each page lives in its own file, and all design choices live in `style.py`, so data logic, ML logic, and UI stay separate.

---

## 📊 About the Data

The app currently uses a **realistic simulated dataset** (see `data_generator.py`) instead of live API calls, so it runs anywhere with no internet dependency.

The structure matches real climate data, so live sources can be swapped in later:
- [NASA POWER](https://power.larc.nasa.gov/) for climate data
- [OpenAQ](https://openaq.org/) for air quality data
- [World Bank Climate Change Knowledge Portal](https://climateknowledgeportal.worldbank.org/) for climate projections

Only `data_generator.py` would need to change.

---

## 🚀 Roadmap

- [ ] Connect to live NASA POWER / OpenAQ APIs
- [ ] Add a facility location map
- [ ] Support uploading your own CSV
- [ ] Deploy a hosted version on Streamlit Community Cloud

---

## 🛠️ Tech Stack

Python · Streamlit · pandas · NumPy · scikit-learn · Plotly
