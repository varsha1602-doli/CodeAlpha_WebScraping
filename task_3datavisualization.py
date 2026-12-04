import pandas as pd
import matplotlib.pyplot as plt
import seaborn as snshttps://raw.githubusercontent.com/datasci

# Load Titanic dataset
url = "encedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)

print("✅ Dataset loaded successfully!")

# Handle missing values for better visualization
df["Age"].fillna(df["Age"].median(), inplace=True)
df["Embarked"].fillna(df["Embarked"].mode()[0], inplace=True)

# Set a clean style
sns.set(style="whitegrid")

# 1️⃣ Pie Chart - Survival Distribution
survival_counts = df["Survived"].value_counts()
labels = ["Not Survived", "Survived"]
plt.figure(figsize=(5,5))
plt.pie(survival_counts, labels=labels, autopct='%1.1f%%', colors=['#ff9999','#66b3ff'])
plt.title("Survival Distribution")
plt.show()

# 2️⃣ Bar Plot - Survival by Gender
plt.figure(figsize=(6,4))
sns.countplot(x="Sex", hue="Survived", data=df, palette="Set2")
plt.title("Survival Count by Gender")
plt.show()

# 3️⃣ Bar Plot - Survival by Passenger Class
plt.figure(figsize=(6,4))
sns.countplot(x="Pclass", hue="Survived", data=df, palette="coolwarm")
plt.title("Survival Count by Passenger Class")
plt.show()

# 4️⃣ Histogram - Age Distribution
plt.figure(figsize=(6,4))
plt.hist(df["Age"], bins=20, color="skyblue", edgecolor="black")
plt.title("Age Distribution of Passengers")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

# 5️⃣ Boxplot - Fare vs Class
plt.figure(figsize=(6,4))
sns.boxplot(x="Pclass", y="Fare", data=df, palette="pastel")
plt.title("Fare Distribution by Passenger Class")
plt.show()

# 6️⃣ Heatmap - Correlation Between Numeric Columns
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(), annot=True, cmap="YlGnBu")
plt.title("Correlation Heatmap")
plt.show()

# 7️⃣ Pairplot - Age, Fare, and Survival
sns.pairplot(df[["Age", "Fare", "Survived"]], hue="Survived", palette="husl")
plt.suptitle("Pairplot: Age, Fare, and Survival", y=1.02)
plt.show()

print("🎯 Data Visualization Completed Successfully!")
