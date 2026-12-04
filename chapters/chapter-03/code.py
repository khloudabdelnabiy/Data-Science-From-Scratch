
# ============================================================
# Data Science from Scratch
# Chapter 03: Visualizing Data
# Practical Matplotlib Examples
# ============================================================

import matplotlib.pyplot as plt
from collections import Counter


# ============================================================
# 1. SIMPLE LINE CHART
# ============================================================

years = [2018, 2019, 2020, 2021, 2022, 2023]
internet_users = [50, 55, 63, 70, 78, 85]

plt.figure(figsize=(8, 5))

plt.plot(
    years,
    internet_users,
    color="green",
    marker="o",
    linestyle="-"
)

plt.title("Internet Users Growth")
plt.xlabel("Year")
plt.ylabel("Users (Millions)")
plt.grid(True)

plt.tight_layout()
plt.show()


# ============================================================
# 2. BAR CHART
# ============================================================

products = ["Laptop", "Mobile", "Tablet", "Monitor"]
sales = [120, 200, 90, 150]

plt.figure(figsize=(8, 5))

plt.bar(
    products,
    sales,
    edgecolor="black"
)

plt.title("Product Sales")
plt.xlabel("Products")
plt.ylabel("Units Sold")

plt.tight_layout()
plt.show()


# ============================================================
# 3. HISTOGRAM USING COUNTER
# ============================================================

grades = [
    83, 95, 91, 87, 70,
    85, 82, 100, 67, 73,
    77, 88, 92, 60, 95
]

# Group grades into intervals of 10
grade_distribution = Counter(
    min((grade // 10) * 10, 90)
    for grade in grades
)

# Sort buckets to ensure correct order
buckets = sorted(grade_distribution.keys())

# Put each bar at the center of its interval
positions = [bucket + 5 for bucket in buckets]

counts = [
    grade_distribution[bucket]
    for bucket in buckets
]

plt.figure(figsize=(8, 5))

plt.bar(
    positions,
    counts,
    width=10,
    edgecolor="black"
)

plt.title("Distribution of Exam Grades")
plt.xlabel("Grade Intervals")
plt.ylabel("Number of Students")

plt.xticks(range(0, 101, 10))
plt.xlim(-5, 105)
plt.ylim(bottom=0)

plt.tight_layout()
plt.show()


# ============================================================
# 4. MISLEADING Y-AXIS
# ============================================================

years = [2022, 2023]
sales = [500, 505]

# First visualization: misleading scale
plt.figure(figsize=(7, 4))

plt.bar(years, sales, width=0.6)

plt.title("Misleading Sales Comparison")
plt.xlabel("Year")
plt.ylabel("Sales")

# Starting y-axis at 499 exaggerates the difference
plt.ylim(499, 506)

plt.tight_layout()
plt.show()


# Second visualization: sensible scale
plt.figure(figsize=(7, 4))

plt.bar(years, sales, width=0.6)

plt.title("Sales Comparison with Honest Scale")
plt.xlabel("Year")
plt.ylabel("Sales")

# Starting at zero shows the actual difference
plt.ylim(0, 550)

plt.tight_layout()
plt.show()


# ============================================================
# 5. MULTIPLE LINE CHARTS
# ============================================================

model_complexity = list(range(1, 10))

variance = [1, 2, 4, 8, 16, 32, 64, 128, 256]
bias_squared = [256, 128, 64, 32, 16, 8, 4, 2, 1]

total_error = [
    v + b
    for v, b in zip(variance, bias_squared)
]

plt.figure(figsize=(9, 5))

plt.plot(
    model_complexity,
    variance,
    label="Variance",
    linestyle="-",
    marker="o"
)

plt.plot(
    model_complexity,
    bias_squared,
    label="Bias Squared",
    linestyle="--",
    marker="s"
)

plt.plot(
    model_complexity,
    total_error,
    label="Total Error",
    linestyle=":",
    marker="^"
)

plt.title("Bias-Variance Tradeoff")
plt.xlabel("Model Complexity")
plt.ylabel("Error")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()


# ============================================================
# 6. SCATTERPLOT
# ============================================================

friends = [70, 65, 72, 63, 71, 64, 60, 64, 67]

minutes = [175, 170, 205, 120, 220, 130, 105, 145, 190]

labels = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]

plt.figure(figsize=(8, 5))

plt.scatter(friends, minutes)

# Annotate each point
for label, friend_count, minute_count in zip(
    labels,
    friends,
    minutes
):
    plt.annotate(
        label,
        xy=(friend_count, minute_count),
        xytext=(5, -5),
        textcoords="offset points"
    )

plt.title("Daily Minutes vs Number of Friends")
plt.xlabel("Number of Friends")
plt.ylabel("Daily Minutes")

plt.tight_layout()
plt.show()


# ============================================================
# 7. SCATTERPLOT WITH EQUAL AXES
# ============================================================

test_1_grades = [99, 90, 85, 97, 80]
test_2_grades = [100, 85, 60, 90, 70]

plt.figure(figsize=(6, 6))

plt.scatter(test_1_grades, test_2_grades)

plt.title("Comparing Two Exam Scores")
plt.xlabel("Test 1 Grade")
plt.ylabel("Test 2 Grade")

# Use the same scale on both axes
plt.axis("equal")

plt.grid(True)
plt.tight_layout()
plt.show()


# ============================================================
# 8. SAVE A FIGURE
# ============================================================

plt.figure(figsize=(8, 5))

plt.plot(years, sales, marker="o")

plt.title("Sales Over Time")
plt.xlabel("Year")
plt.ylabel("Sales")

plt.tight_layout()

# Save chart as an image
plt.savefig(
    "sales_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


print("Chapter 03 examples completed successfully!")
