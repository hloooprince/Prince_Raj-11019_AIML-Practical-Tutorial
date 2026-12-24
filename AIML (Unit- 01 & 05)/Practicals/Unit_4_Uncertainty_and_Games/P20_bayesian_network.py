# Practical 20: Burglary-Alarm Bayesian Network (Joint & Posterior)
p_b, p_e = 0.001, 0.002
p_a_be = {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001}

# Joint P(B=T, E=F, A=T)
joint = p_b * (1 - p_e) * p_a_be[(True, False)]
# Marginal P(A=T)
p_a = sum(
    (p_b if b else 1 - p_b) * (p_e if e else 1 - p_e) * p_a_be[(b, e)]
    for b in [True, False] for e in [True, False]
)
print(f"P(B=T, E=F, A=T) = {joint:.6f}")
print(f"P(A=T)           = {p_a:.6f}")
