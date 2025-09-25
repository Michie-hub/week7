import pandas as pd

# Load CSV file
df = pd.read_csv("students.csv")

# Show first 5 rows
print("First 5 rows:")
print(df.head())

# Basic statistics
print("\nStatistics:")
print(df.describe())

# Total marks
total_marks = df["Marks"].sum()
print(f"\nTotal marks of all students: {total_marks}")

# Average marks
average_marks = df["Marks"].mean()
print(f"Average marks of all students: {average_marks:.2f}")

# Average marks per class
avg_per_class = df.groupby("Class")["Marks"].mean()
print("\nAverage marks per class:")
print(avg_per_class)

# Top scoring student
top_student = df.loc[df["Marks"].idxmax()]
print("\nTop scoring student:")
print(top_student["Name"], "with", top_student["Marks"], "marks")
