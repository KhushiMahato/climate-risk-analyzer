# data_generator.py
# -----------------------------------------------------------------
# This file is responsible for ONE thing: creating the dataset.
#
# NOTE ON DATA SOURCE:
# The original design proposed pulling real data from the
# NASA POWER, OpenAQ, and World Bank CCKP APIs. For a live classroom
# demo, calling live external APIs is risky (no internet, rate
# limits, slow responses). So this app instead uses a realistic,
# clearly-labeled SIMULATED dataset with the same structure real
# data would have. Swapping this file out for real API calls later
# would not require changing any other file in the project.
# -----------------------------------------------------------------

import numpy as np
import pandas as pd

# Using a fixed "seed" means we get the SAME random data every time
# we run the app, so results don't change between demos.
np.random.seed(42)

FACILITY_NAMES = [
    "Ahmedabad Plant", "Pune Unit", "Chennai Works", "Nagpur Facility",
    "Surat Mill", "Jaipur Plant", "Bhopal Unit", "Coimbatore Works",
    "Indore Facility", "Vadodara Plant", "Nashik Unit", "Kanpur Works",
]

NUM_MONTHS = 24  # 2 years of monthly data per facility


def generate_facility_dataset():
    """
    Builds a month-by-month dataset for all 12 facilities.
    Returns a pandas DataFrame with one row per facility per month.
    """
    all_rows = []

    for facility_index, facility_name in enumerate(FACILITY_NAMES):

        # Give each facility a slightly different baseline risk level
        # so some come out High risk and some Low risk (more realistic).
        baseline_temp = 26 + facility_index * 0.9
        baseline_aqi = 60 + facility_index * 8

        for month in range(1, NUM_MONTHS + 1):

            # Simple seasonal pattern using a sine wave, plus random noise
            seasonal_effect = 4 * np.sin(2 * np.pi * month / 12)
            temperature = baseline_temp + seasonal_effect + np.random.normal(0, 1.2)

            humidity = 55 + np.random.normal(0, 8)
            rainfall = max(0, 80 + 40 * np.sin(2 * np.pi * month / 12) + np.random.normal(0, 15))
            air_quality_index = max(20, baseline_aqi + np.random.normal(0, 10))
            downtime_hours = max(0, (temperature - 25) * 1.5 + np.random.normal(0, 3))

            all_rows.append({
                "facility_name": facility_name,
                "month": month,
                "temperature_c": round(temperature, 1),
                "humidity_pct": round(humidity, 1),
                "rainfall_mm": round(rainfall, 1),
                "air_quality_index": round(air_quality_index, 1),
                "downtime_hours": round(downtime_hours, 1),
            })

    dataframe = pd.DataFrame(all_rows)

    # Now calculate a simple composite risk score (0-100) for each row
    dataframe["risk_score"] = calculate_risk_score(dataframe)
    dataframe["risk_category"] = dataframe["risk_score"].apply(score_to_category)

    return dataframe


def calculate_risk_score(dataframe):
    """
    A simple, explainable formula that combines temperature,
    air quality, and downtime into one 0-100 risk score.
    (A simple weighted score that is easy to explain and adjust.)
    """
    score = (
        (dataframe["temperature_c"] - 20) * 2.0
        + (dataframe["air_quality_index"] - 50) * 0.4
        + dataframe["downtime_hours"] * 1.5
    )
    # Keep every score between 0 and 100
    score = score.clip(lower=0, upper=100)
    return score.round(1)


def score_to_category(score):
    """Turns a numeric score into a Low / Medium / High label."""
    if score >= 65:
        return "High"
    elif score >= 40:
        return "Medium"
    else:
        return "Low"


def get_facility_summary(dataframe):
    """
    Collapses the month-by-month data into ONE row per facility,
    showing its average risk score and most common risk category.
    Used on the Home page and Facility Data page.
    """
    summary = (
        dataframe.groupby("facility_name")
        .agg(
            avg_risk_score=("risk_score", "mean"),
            avg_temperature=("temperature_c", "mean"),
            avg_air_quality=("air_quality_index", "mean"),
            total_downtime_hours=("downtime_hours", "sum"),
        )
        .reset_index()
    )
    summary["avg_risk_score"] = summary["avg_risk_score"].round(1)
    summary["avg_temperature"] = summary["avg_temperature"].round(1)
    summary["avg_air_quality"] = summary["avg_air_quality"].round(1)
    summary["risk_category"] = summary["avg_risk_score"].apply(score_to_category)
    summary = summary.sort_values("avg_risk_score", ascending=False).reset_index(drop=True)
    return summary
