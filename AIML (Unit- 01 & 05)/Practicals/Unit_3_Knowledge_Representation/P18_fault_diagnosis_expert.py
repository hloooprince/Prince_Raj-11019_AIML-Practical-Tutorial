# Practical 18: Rule-Based Car Fault Diagnosis Expert System
rules = [
    ({"no_start", "dim_lights"}, "Battery is dead."),
    ({"no_start", "clicking_sound"}, "Starter motor issue."),
    ({"overheating", "low_coolant"}, "Coolant leak."),
    ({"vibrating_brakes"}, "Worn brake pads."),
]

symptoms = {"no_start", "dim_lights"}
diagnosis = [msg for cond, msg in rules if cond.issubset(symptoms)]
print("Diagnosis:", diagnosis or ["Consult a mechanic."])
