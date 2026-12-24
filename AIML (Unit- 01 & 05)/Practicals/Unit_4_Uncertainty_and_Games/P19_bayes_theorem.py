# Practical 19: Bayes' Theorem for Medical Diagnosis
p_d = 0.01          # P(Disease)
p_pos_d = 0.99      # P(Positive | Disease)
p_pos_nd = 0.05     # P(Positive | No Disease)

p_pos = p_pos_d * p_d + p_pos_nd * (1 - p_d)
p_d_pos = (p_pos_d * p_d) / p_pos
print(f"P(Disease | Positive) = {p_d_pos:.4f}")
