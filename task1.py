import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns  # used for heatmaps

# Load the CSV file
df = pd.read_csv("data.csv")

# Display first few rows
print(df.head())

print(df.info())
print(df.describe())

average_salary = df["Salary"].mean()
print(f"Average Salary: {average_salary}")

avg_salary_dept = df.groupby("Department")["Salary"].mean()

avg_salary_dept.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.show()

plt.scatter(df["Experience"], df["Salary"], color='green')
plt.title("Salary vs Experience")
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.show()

corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()


