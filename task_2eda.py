import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

# Show basic info
print("✅ Dataset loaded successfully!")
print("\n🔹 First 5 rows:")
print(df.head())

print("\n🔹 Dataset Shape:", df.shape)
print("\n🔹 Column Names:", df.columns.tolist())

# Basic data info
print("\n🔹 Data Types and Missing Values:")
print(df.info())

print("\n🔹 Missing Values Count:")
print(df.isnull().sum())

# Basic statistical summary
print("\n🔹 Statistical Summary:")
print(df.describe())

# Fill missing values for Age and Embarked
df["Age"].fillna(df["Age"].median(), inplace=True)
df["Embarked"].fillna(df["Embarked"].mode()[0], inplace=True)

# Check again
print("\n✅ Missing values handled successfully!")

# Visualization 1: Count of Survivors
sns.countplot(x="Survived", data=df)
plt.title("Count of Survived vs Not Survived")
plt.show()

# Visualization 2: Gender vs Survival
sns.countplot(x="Sex", hue="Survived", data=df)
plt.title("Gender vs Survival Rate")
plt.show()

# Visualization 3: Survival by Passenger Class
sns.countplot(x="Pclass", hue="Survived", data=df)
plt.title("Passenger Class vs Survival Rate")
plt.show()

# Visualization 4: Age Distribution
plt.hist(df["Age"], bins=20, color="skyblue", edgecolor="black")
plt.title("Age Distribution of Passengers")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

# Visualization 5: Correlation Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

print("\n🎯 EDA Completed Successfully!")
