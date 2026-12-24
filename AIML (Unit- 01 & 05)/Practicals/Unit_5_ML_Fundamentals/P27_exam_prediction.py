# Practical 27: Student Exam Outcome Prediction
def predict_exam(attendance, internal_marks):
    return "Pass" if (attendance >= 75 and internal_marks >= 40) else "At Risk / Fail"

print("82% att, 55 marks ->", predict_exam(82, 55))
print("60% att, 35 marks ->", predict_exam(60, 35))
