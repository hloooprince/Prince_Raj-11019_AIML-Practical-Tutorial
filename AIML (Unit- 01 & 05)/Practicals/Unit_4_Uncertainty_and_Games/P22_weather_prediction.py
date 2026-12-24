# Practical 22: Probabilistic Weather Prediction (Naive Bayes style)
# Prior P(Rain)=0.3, P(Sunny)=0.7
p_rain, p_sun = 0.3, 0.7
p_hum_high_rain, p_hum_high_sun = 0.8, 0.2

p_rain_given_hum = (p_hum_high_rain * p_rain) / (p_hum_high_rain * p_rain + p_hum_high_sun * p_sun)
print(f"P(Rain | High Humidity) = {p_rain_given_hum:.4f}")
print("Prediction:", "Rain" if p_rain_given_hum > 0.5 else "Sunny")
