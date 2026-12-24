# Practical 17: Legal Eligibility Checker (Rule-Based)
def check_eligibility(age, citizen=True):
    return {
        "voting": age >= 18 and citizen,
        "driving": age >= 18,
        "employment": age >= 18,
    }

print("Age 20, Citizen:", check_eligibility(20, True))
print("Age 16, Citizen:", check_eligibility(16, True))
