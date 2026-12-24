# Practical 21: Uncertain Reasoning with Confidence Factors (CF)
def combine_cf(cf1, cf2):
    if cf1 > 0 and cf2 > 0:
        return cf1 + cf2 * (1 - cf1)
    if cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1 + cf1)
    return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))

print("Combined CF(0.6, 0.5):", round(combine_cf(0.6, 0.5), 4))
