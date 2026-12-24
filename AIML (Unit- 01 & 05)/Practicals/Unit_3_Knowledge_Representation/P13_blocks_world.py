# Practical 13: Blocks World State Validity Checker
state = {
    "on": {"A": "B", "B": "table", "C": "table"},
    "clear": {"A": True, "B": False, "C": True},
}

def is_valid(s):
    for blk, under in s["on"].items():
        if under != "table" and s["clear"].get(under, False):
            return False, f"{under} cannot be clear while {blk} is on it."
    return True, "Valid Blocks World state."

print(is_valid(state))
