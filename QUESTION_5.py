import sys

# Add the path where openpyxl is installed
sys.path.append(r"C:\Users\Ismaeil\AppData\Roaming\Python\Python311\site-packages")

import pandas as pd
from collections import Counter
import re

# Step 1: Load the Excel file
file_path = "sentiment_master.xlsx"  # Change path if needed
df = pd.read_excel(file_path, engine='openpyxl')

# Step 2: Define a function to clean and tokenize text
def clean_and_tokenize(text):
    text = str(text).lower()  # Convert to lowercase
    text = re.sub(r"[^\w\s]", "", text)  # Remove punctuation
    return text.split()

# Step 3: Separate positive and negative reviews
positive_reviews = df[df["Rating"] == 1]["Review"].tolist()
negative_reviews = df[df["Rating"] == 0]["Review"].tolist()

# Step 4: Tokenize and flatten the lists
positive_words = [word for review in positive_reviews for word in clean_and_tokenize(review)]
negative_words = [word for review in negative_reviews for word in clean_and_tokenize(review)]

# Step 5: Count word frequencies
positive_freq = Counter(positive_words)
negative_freq = Counter(negative_words)

# Step 6: Get top 10 most common words
top_positive = positive_freq.most_common(10)
top_negative = negative_freq.most_common(10)

# Step 7: Create DataFrames for output
df_top_positive = pd.DataFrame(top_positive, columns=["Word", "Frequency_Positive"])
df_top_negative = pd.DataFrame(top_negative, columns=["Word", "Frequency_Negative"])

# Step 8: Merge results into one table
df_top_words = pd.merge(df_top_positive, df_top_negative, on="Word", how="outer").fillna(0)

# Optional: Print or export the result
print(df_top_words)
df_top_words.to_csv("top_words_by_sentiment.csv", index=False)


