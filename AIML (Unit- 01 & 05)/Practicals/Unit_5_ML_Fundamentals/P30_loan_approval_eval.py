# Practical 30: Loan Approval Rule-Based Classifier + Metrics
data = [
    (60000, 720, 1), (30000, 580, 0), (80000, 750, 1),
    (25000, 610, 0), (45000, 680, 1), (40000, 620, 0),
]

tp = tn = fp = fn = 0
for income, score, actual in data:
    pred = 1 if (income >= 45000 and score >= 650) else 0
    if pred == 1 and actual == 1: tp += 1
    elif pred == 0 and actual == 0: tn += 1
    elif pred == 1 and actual == 0: fp += 1
    else: fn += 1

prec = tp / (tp + fp) if (tp + fp) else 0
rec  = tp / (tp + fn) if (tp + fn) else 0
f1   = 2 * prec * rec / (prec + rec) if (prec + rec) else 0
print(f"Precision={prec:.2f}, Recall={rec:.2f}, F1={f1:.2f}")
