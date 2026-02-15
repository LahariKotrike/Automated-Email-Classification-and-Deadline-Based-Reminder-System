#import datetime
#from calendar_service import create_event

#start = datetime.datetime(2026, 2, 16, 16, 0)
#end = start + datetime.timedelta(hours=1)

#create_event(
#    summary="Test Meeting from AI System",
 #   start_time=start,
  #  end_time=end
#)

import datetime
from calendar_service import create_event
from classifier import extract_date, model, vectorizer
from database import create_table,insert_event
create_table()
# 🔥 EMAIL INPUT (you can later replace this with real emails)
email_text = """

Thanks
"""

# Step 1: Predict
X = vectorizer.transform([email_text])
prediction = model.predict(X)[0]
label = "Reminder" if prediction == 1 else "Not Reminder"
print("Prediction:", "Reminder" if prediction == 1 else "Not Reminder")

# Step 2: If it's a reminder → Extract date and create event
if prediction == 1:
    results = extract_date(email_text)

    if results:
        # Take the first extracted date
        match_text, event_date = results[0]

        print("Extracted Date:", event_date)

        # Default duration: 1 hour
        end_time = event_date + datetime.timedelta(hours=1)

        # Create calendar event
        google_event_id=create_event(
            summary=email_text.strip(),
            start_time=event_date,
            end_time=end_time
        )
        insert_event(email_text=email_text,label=label,start_time=event_date,end_time=end_time,google_event_id=google_event_id)

    else:
        print("No date found in email.")

else:
    print("Not a reminder. No event created.")
