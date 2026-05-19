# =====================================
# AI-Based CGPA Optimizer (Greedy Algo)
# =====================================

total_points = 0
total_credits = 0
courses = []

# -------------------------
# Input Number of Courses
# -------------------------
n = int(input("How many courses completed? "))

# -------------------------
# Taking Course Information
# -------------------------
for i in range(n):

    print(f"\nCourse {i+1}")

    name = input("Course name: ")
    credit = float(input("Course credit: "))
    grade = float(input("Grade point (0-4): "))

    total_points += credit * grade
    total_credits += credit

    courses.append({
        "name": name,
        "credit": credit,
        "grade": grade
    })

# -------------------------
# Current CGPA
# -------------------------
cgpa = total_points / total_credits

print("\n======================")
print("Current CGPA =", round(cgpa, 2))
print("======================")

# -------------------------
# Target CGPA Prediction
# -------------------------
choice = input("\nWant target CGPA prediction? (yes/no): ")

if choice.lower() == "yes":

    target = float(input("Enter target CGPA: "))
    remaining = float(input("Remaining credits: "))

    required = (
        (target * (total_credits + remaining))
        - total_points
    ) / remaining

    print("\nRequired GPA =", round(required, 2))

    if required > 4:
        print("Target NOT possible")
    elif required >= 3.7:
        print("Target possible but difficult")
    else:
        print("Target achievable")

# -------------------------
# GREEDY ALGORITHM SECTION
# -------------------------
choice2 = input("\nWant AI study plan? (yes/no): ")

if choice2.lower() == "yes":

    # Greedy Priority Calculation
    for c in courses:

        # Higher credit + lower grade = more important
        c["priority"] = (
            (4 - c["grade"]) * c["credit"] * 10
        )

        # AI Study Recommendation
        if c["priority"] >= 25:
            c["level"] = "HIGH"
            c["study"] = "4 hours/day"

        elif c["priority"] >= 15:
            c["level"] = "MEDIUM"
            c["study"] = "2 hours/day"

        else:
            c["level"] = "LOW"
            c["study"] = "1 hour/day"

    # Greedy Sorting
    courses.sort(
        key=lambda x: x["priority"],
        reverse=True
    )

    # -------------------------
    # Final AI Recommendation
    # -------------------------
    print("\n========== AI STUDY PLAN ==========")

    for c in courses:

        print("\nCourse:", c["name"])
        print("Credit:", c["credit"])
        print("Grade:", c["grade"])
        print("Priority Score:", round(c["priority"], 2))
        print("Priority Level:", c["level"])
        print("Recommended Study:", c["study"])

print("\nProgram Finished")