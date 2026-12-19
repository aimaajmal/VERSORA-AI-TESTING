
import pickle
import re

# Load trained model
with open("model/marketing_model.pkl", "rb") as file:
    model = pickle.load(file)

# Load TF-IDF vectorizer
with open("model/tfidf_vectorizer.pkl", "rb") as file:
    vectorizer = pickle.load(file)


# Text cleaning function
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


# Test marketing requests
while True:

    user_input = input("\nEnter your marketing request (or type exit): ")

    if user_input.lower() == "exit":
        print("VERSORA AI Testing Ended!")
        break

    cleaned_text = clean_text(user_input)

    # Convert text into numerical features
    text_vector = vectorizer.transform([cleaned_text])

    # Predict category
    prediction = model.predict(text_vector)

    print("\nPredicted Category:", prediction[0])
