import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import joblib
import pandas as pd
import plotly.graph_objects as go

from advisory import get_advice
from voice_analysis import record_voice, calculate_stress

# Load model
model = joblib.load("risk_model.pkl")

# ---------------- TITLE ----------------
st.title("AI Early Disease Risk Detection System")

# ---------------- USER INPUT ----------------
st.header("Health Data Input")

col1, col2 = st.columns(2)

with col1:
    hrv = st.slider("Heart Rate Variability", 20, 100, 50)
    sleep = st.slider("Sleep Hours", 3, 10, 7)

with col2:
    activity = st.slider("Daily Activity Level (steps)", 1000, 15000, 5000)
    voice = st.slider("Voice Stress Level", 0.0, 1.0, 0.5)

# ---------------- VOICE STRESS ----------------
st.markdown("## 🎤 Voice Stress Detection")

if st.button("Record Voice for Stress Detection"):

    audio = record_voice()

    stress_level = calculate_stress(audio)

    st.write("Detected Stress Level:", round(stress_level,2))

    st.progress(float(stress_level))

# ---------------- ANALYZE BUTTON ----------------
if st.button("Analyze Risk"):

    # Correct feature names used during model training
    feature_names = ["hrv","sleep_hours","activity_level","voice_stress"]

    input_data = [[hrv, sleep, activity, voice]]

    input_df = pd.DataFrame(input_data, columns=feature_names)

    prediction = model.predict(input_df)[0]

    st.subheader(f"Predicted Risk Level: {prediction}")

    st.write(get_advice(prediction))

# ---------------- HEALTH SCORE ----------------

    health_score = int(
        (hrv/100)*25 +
        (sleep/10)*25 +
        (activity/15000)*25 +
        (1-voice)*25
    )

    st.markdown("## 🧠 AI Health Score")

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=health_score,
        title={'text': "Health Score"},
        gauge={
            'axis': {'range': [0, 100]},
            'steps': [
                {'range': [0, 40], 'color': "red"},
                {'range': [40, 70], 'color': "yellow"},
                {'range': [70, 100], 'color': "green"}
            ],
        }
    ))

    st.plotly_chart(fig)

# ---------------- SMARTWATCH DATA ----------------

    st.markdown("## ⌚ Upload Smartwatch Data")

    uploaded_file = st.file_uploader("Upload Wearable CSV Data", type=["csv"])

    if uploaded_file is not None:

        wearable_data = pd.read_csv(uploaded_file)

        st.success("Wearable Data Uploaded Successfully")

        st.dataframe(wearable_data)

        st.line_chart(wearable_data)

# ---------------- WEEKLY HEALTH TRACKING ----------------

    st.markdown("## 📅 Weekly Health Tracking")

    week_hrv = st.slider("Weekly Average HRV", 20,100,60)
    week_sleep = st.slider("Weekly Average Sleep",3,10,7)
    week_activity = st.slider("Weekly Average Activity",1000,15000,6000)
    week_voice = st.slider("Weekly Average Voice Stress",0.0,1.0,0.5)

# ---------------- WEEKLY TREND ----------------

    st.markdown("## 📈 Weekly Health Trend")

    trend_data = pd.DataFrame({
        "Signals": ["HRV","Sleep","Activity","Voice Stress"],
        "Values": [week_hrv,week_sleep,week_activity,week_voice]
    })

    st.line_chart(trend_data.set_index("Signals"))

# ---------------- RISK INDICATOR ----------------

    st.markdown("## 🚨 Health Risk Indicator")

    if prediction == 0:
        st.success("🟢 LOW RISK")

    elif prediction == 1:
        st.warning("🟡 MODERATE RISK")

    else:
        st.error("🔴 HIGH RISK")

# ---------------- HEALTH METRICS ----------------

    st.markdown("## 📊 Health Metrics")

    col1,col2,col3,col4 = st.columns(4)

    col1.metric("❤️ HRV", hrv)
    col2.metric("😴 Sleep", sleep)
    col3.metric("🏃 Activity", activity)
    col4.metric("🎤 Voice Stress", voice)

# ---------------- SIGNAL PROGRESS ----------------

    st.markdown("## 📊 Signal Strength")

    st.write("Heart Rate Variability")
    st.progress(hrv/100)

    st.write("Sleep Stability")
    st.progress(sleep/10)

    st.write("Activity Level")
    st.progress(activity/15000)

    st.write("Voice Stress")
    st.progress(voice)

# ---------------- RADAR CHART ----------------

    st.markdown("## 🕸 Health Radar Chart")

    categories = ["HRV", "Sleep", "Activity", "Voice"]

    values = [hrv/100, sleep/10, activity/15000, voice]

    values += values[:1]

    angles = np.linspace(0, 2*np.pi, len(categories), endpoint=False).tolist()
    angles += angles[:1]

    fig = plt.figure()

    ax = fig.add_subplot(111, polar=True)

    ax.plot(angles, values)

    ax.fill(angles, values, alpha=0.25)

    ax.set_xticks(angles[:-1])

    ax.set_xticklabels(categories)

    st.pyplot(fig)