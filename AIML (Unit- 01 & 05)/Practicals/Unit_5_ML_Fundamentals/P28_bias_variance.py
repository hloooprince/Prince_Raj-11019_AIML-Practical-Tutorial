# Practical 28: Bias-Variance Tradeoff Demo (Varying Thresholds)
scores = [0.2, 0.35, 0.5, 0.65, 0.8, 0.9]
y_true = [0, 0, 0, 1, 1, 1]

for t in [0.3, 0.5, 0.8]:
    preds = [1 if s >= t else 0 for s in scores]
    acc = sum(p == y for p, y in zip(preds, y_true)) / len(y_true)
    print(f"Threshold={t:.1f} -> Accuracy={acc:.2f} (preds={preds})")
