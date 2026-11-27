import pandas as pd
import matplotlib.pyplot as plt

# Create student data
data = {
    "Student": [
        "Rahul", "Priya", "Amit", "Neha", "Rohit",
        "Anjali", "Vikas", "Pooja", "Karan", "Sneha"
    ],
    "Math": [85, 92, 67, 88, 55, 95, 73, 81, 62, 90],
    "Science": [90, 88, 72, 95, 60, 93, 75, 84, 68, 91],
    "English": [78, 91, 65, 89, 58, 96, 70, 87, 64, 94],
    "Attendance": [95, 98, 80, 96, 70, 99, 85, 90, 75, 97],
    "Study_Hours": [4, 6, 2, 5, 1, 7, 3, 4, 2, 6]
}

df = pd.DataFrame(data)

print(df)
print(df.info())
print("Ram-------------------")
print(df.shape)
print("Ram-------------------")
print("Ram-------------------")

print(df.columns)