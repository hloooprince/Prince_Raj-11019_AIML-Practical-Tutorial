# Practical 14: University Course Advisory System
courses = {
    "data": "Machine Learning",
    "web": "Full-Stack Development",
    "security": "Cybersecurity",
    "ai": "Artificial Intelligence",
}

interest = "ai"  # change or use input()
print(f"Recommended elective for '{interest}': {courses.get(interest, 'General CS Elective')}")
