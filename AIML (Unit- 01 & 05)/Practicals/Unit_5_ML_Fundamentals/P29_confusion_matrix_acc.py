# Practical 29: Accuracy from Confusion Matrix
TP, TN, FP, FN = 45, 40, 10, 5
accuracy = (TP + TN) / (TP + TN + FP + FN) * 100
print(f"TP={TP}, TN={TN}, FP={FP}, FN={FN} -> Accuracy = {accuracy:.2f}%")
