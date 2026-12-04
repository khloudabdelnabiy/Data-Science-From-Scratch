"""
- Topics:
- Line Charts
- Bar Charts
- Histograms
- Multiple Line Charts
- Scatterplots
- Misleading Visualizations
- Mini Dashboard
"""

import matplotlib.pyplot as plt


# =========================================================
# Exercise 1: Line Chart - Monthly Revenue
# =========================================================

def exercise_1():
    months = [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ]

    revenue = [
        12000, 15000, 13500, 18000,
        20000, 22000, 19000, 25000,
        27000, 26000, 30000, 35000
    ]

    plt.figure(figsize=(10, 5))

    plt.plot(
        months,
        revenue,
        marker="o",
        linestyle="-"
    )

    plt.title("Monthly Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue ($)")
    plt.grid(True)

    plt.tight_layout()
    plt.show()


# =========================================================
# Exercise 2: Bar Chart - Product Sales
# =========================================================

def exercise_2():
    products = [
        "Laptop",
        "Mobile",
        "Tablet",
        "Headphones",
        "Smartwatch"
    ]

    sales = [120, 250, 90, 180, 150]

    plt.figure(figsize=(9, 5))

    plt.bar(products, sales)

    plt.title("Product Sales")
    plt.xlabel("Product")
    plt.ylabel("Units Sold")

    plt.tight_layout()
    plt.show()


# =========================================================
# Exercise 3: Histogram - Grade Distribution
# =========================================================

def exercise_3():
    grades = [
        55, 60, 65, 70, 72,
        75, 78, 80, 82, 85,
        88, 90, 92, 95, 98,
        67, 73, 77, 84, 89,
        91, 76, 69, 83, 87
    ]

    plt.figure(figsize=(9, 5))

    plt.hist(
        grades,
        bins=5,
        edgecolor="black"
    )

    plt.title("Student Grade Distribution")
    plt.xlabel("Grade")
    plt.ylabel("Number of Students")

    plt.tight_layout()
    plt.show()


# =========================================================
# Exercise 4: Multiple Line Charts
# Training Error vs Validation Error
# =========================================================

def exercise_4():
    epochs = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    training_error = [
        0.80, 0.65, 0.50, 0.38, 0.28,
        0.20, 0.14, 0.10, 0.07, 0.05
    ]

    validation_error = [
        0.85, 0.70, 0.58, 0.48, 0.42,
        0.40, 0.43, 0.47, 0.52, 0.58
    ]

    plt.figure(figsize=(9, 5))

    plt.plot(
        epochs,
        training_error,
        marker="o",
        label="Training Error"
    )

    plt.plot(
        epochs,
        validation_error,
        marker="s",
        label="Validation Error"
    )

    plt.title("Training vs Validation Error")
    plt.xlabel("Epoch")
    plt.ylabel("Error")

    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.show()


# =========================================================
# Exercise 5: Scatterplot
# Hours Studied vs Exam Scores
# =========================================================

def exercise_5():
    hours_studied = [
        1, 2, 3, 4, 5,
        6, 7, 8, 9, 10
    ]

    exam_scores = [
        50, 55, 60, 65, 70,
        75, 78, 85, 90, 95
    ]

    plt.figure(figsize=(8, 5))

    plt.scatter(
        hours_studied,
        exam_scores
    )

    plt.title("Study Hours vs Exam Scores")
    plt.xlabel("Hours Studied")
    plt.ylabel("Exam Score")

    plt.grid(True)

    plt.tight_layout()
    plt.show()


# =========================================================
# Exercise 6: Misleading Visualization
# =========================================================

def exercise_6():
    years = ["2023", "2024"]
    revenue = [500, 505]

    # Misleading chart:
    # The Y-axis starts from 499 instead of zero.

    plt.figure(figsize=(8, 5))

    plt.bar(years, revenue)

    plt.ylim(499, 506)

    plt.title("Misleading Revenue Comparison")
    plt.xlabel("Year")
    plt.ylabel("Revenue")

    plt.tight_layout()
    plt.show()

    # Better visualization:
    # The Y-axis starts from zero.

    plt.figure(figsize=(8, 5))

    plt.bar(years, revenue)

    plt.ylim(0, 550)

    plt.title("Accurate Revenue Comparison")
    plt.xlabel("Year")
    plt.ylabel("Revenue")

    plt.tight_layout()
    plt.show()


# =========================================================
# Exercise 7: Mini Data Visualization Dashboard
# =========================================================

def exercise_7():
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

    revenue = [10000, 12000, 11500, 15000, 18000, 20000]

    products = ["Laptop", "Mobile", "Tablet", "Watch"]

    product_sales = [120, 250, 90, 150]

    customer_ages = [
        18, 20, 22, 25, 28, 30, 32, 35,
        38, 40, 42, 45, 48, 50, 55, 60
    ]

    marketing_budget = [
        1000, 1500, 2000, 2500,
        3000, 3500, 4000, 4500
    ]

    new_customers = [
        50, 60, 65, 80,
        90, 100, 110, 125
    ]

    fig, axes = plt.subplots(
        2,
        2,
        figsize=(12, 9)
    )

    # Plot 1: Revenue over time
    axes[0, 0].plot(
        months,
        revenue,
        marker="o"
    )

    axes[0, 0].set_title("Monthly Revenue")
    axes[0, 0].set_xlabel("Month")
    axes[0, 0].set_ylabel("Revenue")

    # Plot 2: Product sales
    axes[0, 1].bar(
        products,
        product_sales
    )

    axes[0, 1].set_title("Product Sales")
    axes[0, 1].set_xlabel("Product")
    axes[0, 1].set_ylabel("Units Sold")

    # Plot 3: Customer age distribution
    axes[1, 0].hist(
        customer_ages,
        bins=5,
        edgecolor="black"
    )

    axes[1, 0].set_title("Customer Age Distribution")
    axes[1, 0].set_xlabel("Age")
    axes[1, 0].set_ylabel("Frequency")

    # Plot 4: Marketing budget vs new customers
    axes[1, 1].scatter(
        marketing_budget,
        new_customers
    )

    axes[1, 1].set_title("Marketing Budget vs New Customers")
    axes[1, 1].set_xlabel("Marketing Budget")
    axes[1, 1].set_ylabel("New Customers")

    plt.tight_layout()
    plt.show()


# =========================================================
# Main Function
# =========================================================

if __name__ == "__main__":

    print("Chapter 03 - Exercise Solutions")

    # Uncomment one exercise at a time to run it.

    # exercise_1()
    # exercise_2()
    # exercise_3()
    # exercise_4()
    # exercise_5()
    # exercise_6()
    # exercise_7()

