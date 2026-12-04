import pandas as pd
from textblob import TextBlob
import seaborn as sns
import matplotlib.pyplot as plt

# 🧠 Step 1: Create or load a sample dataset
data = {
    "Review": [
        "I love this product! It’s really amazing.",
        "Worst experience ever, totally disappointed.",
        "It’s okay, not great but not bad either.",
        "Excellent quality, will buy again!",
        "The service was terrible and slow.",
        "Pretty decent overall, could be better.",
        "Absolutely fantastic! Highly recommend it.",
        "Not worth the price.",
        "Very helpful and easy to use.",
        "I hate this, waste of money!"
    ]
}

df = pd.DataFrame(data)
print("✅ Dataset Created Successfully!\n")
print(df)

# 🧠 Step 2: Function to get sentiment polarity and label
def get_sentiment(text):
    analysis = TextBlob(text)
    if analysis.sentiment.polarity > 0:
        return "Positive"
    elif analysis.sentiment.polarity == 0:
        return "Neutral"
    else:
        return "Negative"

# 🧠 Step 3: Apply sentiment analysis
df["Sentiment"] = df["Review"].apply(get_sentiment)

# 🧠 Step 4: Display results
print("\n🔹 Sentiment Analysis Results:")
print(df)

# 🧠 Step 5: Count of sentiments
sentiment_counts = df["Sentiment"].value_counts()
print("\n🔹 Sentiment Counts:")
print(sentiment_counts)

# 🧠 Step 6: Visualization
sns.countplot(x="Sentiment", data=df, palette="pastel")
plt.title("Sentiment Distribution")
plt.xlabel("Sentiment Type")
plt.ylabel("Number of Reviews")
plt.show()

# 🧠 Step 7: Pie Chart for better understanding
plt.figure(figsize=(5,5))
plt.pie(sentiment_counts, labels=sentiment_counts.index, autopct="%1.1f%%", colors=["#66b3ff","#99ff99","#ff9999"])
plt.title("Sentiment Breakdown")
plt.show()

print("\n🎯 Sentiment Analysis Completed Successfully!")
