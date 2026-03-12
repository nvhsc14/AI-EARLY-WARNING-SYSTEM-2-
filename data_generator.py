import pandas as pd
import numpy as np

np.random.seed(42)

data = pd.DataFrame({
    "hrv": np.random.normal(50, 10, 500),
    "sleep_hours": np.random.normal(7, 1.5, 500),
    "activity_level": np.random.normal(5000, 2000, 500),
    "voice_stress": np.random.normal(0.5, 0.2, 500)
})

# Create risk based on simple logic
conditions = [
    (data["hrv"] < 40) & (data["sleep_hours"] < 6),
    (data["hrv"] < 45),
]

choices = ["High", "Moderate"]

data["risk"] = np.select(conditions, choices, default="Low")

data.to_csv("health_data.csv", index=False)
print("Dataset created!")

