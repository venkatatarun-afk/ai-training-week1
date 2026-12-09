import pandas as pd
import matplotlib.pyplot as plt

# Read employee CSV file
df = pd.read_csv("employees.csv")


# =====================================
# CHART 1: Average Salary per Department
# =====================================

avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))

bars = plt.bar(
    avg_salary.index,
    avg_salary.values,
    color="skyblue"
)

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Display values on bars
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.0f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()
plt.savefig("department_salary.png")
plt.close()


# =====================================
# CHART 2: Histogram of Salaries
# =====================================

plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"],
    bins=5,
    color="orange",
    edgecolor="black"
)

plt.title("Distribution of Employee Salaries")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.savefig("salary_histogram.png")
plt.close()


# =====================================
# CHART 3: Scatter Plot (ID vs Salary)
# =====================================

plt.figure(figsize=(8, 5))

departments = df["department"].unique()

for department in departments:
    department_data = df[df["department"] == department]

    plt.scatter(
        department_data["id"],
        department_data["salary"],
        label=department,
        s=100
    )

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")

plt.legend(title="Department")

plt.tight_layout()
plt.savefig("employee_scatter.png")
plt.close()


# =====================================
# CHART 4: Monthly Sales Line Chart
# =====================================

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(
    months,
    sales,
    marker="o",
    color="green",
    linestyle="-",
    linewidth=2
)

plt.title("Monthly Sales (January to June)")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.grid(True)

plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.close()


print("All 4 charts created successfully!")