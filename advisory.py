def get_advice(risk):
    if risk == "Low":
        return "Maintain healthy lifestyle. Continue monitoring."
    elif risk == "Moderate":
        return "Improve sleep and physical activity. Consider medical check-up."
    else:
        return "High risk detected. Consult healthcare professional immediately."