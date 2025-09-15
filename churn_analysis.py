import pandas as pd
import random

# Step 1: Create CSV file
random.seed(42)
n = 50

data = {
    "CustomerID": range(1, n+1),
    "Gender": [random.choice(["Male", "Female"]) for _ in range(n)],
    "Age": [random.randint(20, 65) for _ in range(n)],
    "Tenure": [random.randint(1, 24) for _ in range(n)],
    "Contract": [random.choice(["Month-to-Month", "One year", "Two year"]) for _ in range(n)],
    "MonthlyCharges": [random.randint(30, 120) for _ in range(n)],
    "Churn": [random.choice(["Yes", "No"]) for _ in range(n)]
}

df = pd.DataFrame(data)
df.to_csv("customer_churn.csv", index=False)
print("✅ CSV file created successfully: customer_churn.csv")
# Step 2: Load and Explore CSV
df = pd.read_csv("customer_churn.csv")

print("\n🔹 First 5 rows:")
print(df.head())

print("\n🔹 Dataset Info:")
print(df.info())

print("\n🔹 Summary Statistics:")
print(df.describe())

# Step 3: Data Analysis
print("\n🔹 Churn Count:")
print(df["Churn"].value_counts())

print("\n🔹 Average Tenure by Churn:")
print(df.groupby("Churn")["Tenure"].mean())

print("\n🔹 Average Monthly Charges by Churn:")
print(df.groupby("Churn")["MonthlyCharges"].mean())

print("\n🔹 Churn Rate by Contract Type:")
print(df.groupby("Contract")["Churn"].value_counts(normalize=True).unstack())

# Step 4: Visualization
import matplotlib.pyplot as plt
import seaborn as sns

sns.countplot(data=df, x="Churn")
plt.title("Customer Churn Count")
plt.show()

sns.countplot(data=df, x="Contract", hue="Churn")
plt.title("Churn by Contract Type")
plt.show()

sns.histplot(data=df[df["Churn"]=="Yes"], x="Tenure", bins=10, kde=True, color="red")
plt.title("Tenure Distribution of Churned Customers")
plt.show()

sns.boxplot(data=df, x="Churn", y="MonthlyCharges")
plt.title("Monthly Charges vs Churn")
plt.show()
