
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("example.csv") # Read the CSV file
courses = ["course1", "course2", "course3", "course4"] # Select the courses
data[courses] = data[courses] + 5 # Add 5 bonus points to every course
data[courses] = data[courses].clip(upper=30) # Replace grades greater than 30 with 30
data.to_csv("example_bonus.csv", index=False) # Save the modified data
print(data)

plt.figure(figsize=(10, 8))

plt.subplot(2, 2, 1)
plt.hist(data["course1"], bins=10, edgecolor="black")
plt.title("Course 1")

plt.subplot(2, 2, 2)
plt.hist(data["course2"], bins=10, edgecolor="black")
plt.title("Course 2")

plt.subplot(2, 2, 3)
plt.hist(data["course3"], bins=10, edgecolor="black")
plt.title("Course 3")

plt.subplot(2, 2, 4)
plt.hist(data["course4"], bins=10, edgecolor="black")
plt.title("Course 4")

plt.tight_layout()
plt.show()


