import joblib
import dateparser
import re

# Load saved model and vectorizer
model = joblib.load("models/naive_bayes_model.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")

from dateparser.search import search_dates
import datetime
def extract_date(text):
    try:
        results = search_dates(
            text,
            settings={"PREFER_DATES_FROM": "future"}
        )

        if not results:
            return None

        cleaned_results = []

        for match_text, date in results:
            
            # If time not mentioned, set default 09:00 AM
            if date.hour == datetime.datetime.now().hour:
                if not any(t in match_text.lower() for t in ["am", "pm", ":", "at"]):
                    date = date.replace(hour=9, minute=0, second=0, microsecond=0)

            cleaned_results.append((match_text, date))

        return cleaned_results

    except Exception:
        return None



# 🔥 NEW TEST EMAIL
email_text = """Our call is moved to next Friday at 10 PM.


Thanks
"""

# Step 1: Predict
X = vectorizer.transform([email_text])
prediction = model.predict(X)[0]

print("Prediction:", "Reminder" if prediction == 1 else "Not Reminder")

# Step 2: Extract Date
if prediction == 1:
    date = extract_date(email_text)
    print("Extracted Date:", date)

