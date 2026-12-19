
import pandas as pd
import re

# Load our marketing dataset
df = pd.read_csv("dataset/marketing_dataset.csv")

# Function to clean text
def clean_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text


# Apply cleaning to all marketing requests
df['text'] = df['text'].apply(clean_text)

# Display cleaned dataset
print("Cleaned Marketing Dataset:")
print(df.head(10))

print("\nTotal Records:", len(df))
print("\nCategories:")
print(df['category'].value_counts())
