import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data.csv")

print("Original Dataset:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values with mean
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

# Remove duplicates
df = df.drop_duplicates()

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

print("\nCleaned Dataset:")
print(df)

# Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

# Visualization
plt.figure(figsize=(8,5))
plt.plot(df["Date"], df["Sales"], marker="o")
plt.title("Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.grid(True)
plt.show()