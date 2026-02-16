
'''from calendar_service import create_event, delete_event
from database import (
    create_table,
    insert_event,
    get_event_by_summary,
    delete_event_from_db
)
from classifier import process_email, extract_title
import datetime

create_table()

email_text = """
AI meeting is rescheduled at next Thursday at 3 PM.
Thanks
"""

result = process_email(email_text)

if not result["is_reminder"]:
    print("Not a reminder.")
else:

    title = extract_title(email_text)

    # 🔥 Detect reschedule
    if "moved" in email_text.lower() or "reschedule" in email_text.lower():
        print("🔁 Reschedule detected")

        print("Searching for:", title)
        existing = get_event_by_summary(title)
        print("Found:", existing)

        #existing = get_event_by_summary(title)

        if existing:
            db_id, google_event_id = existing

            # Delete old Google event
            delete_event(google_event_id)

            # Delete from DB
            delete_event_from_db(db_id)

            print("Old matching event deleted.")

    # Create new event
    if result["event_date"]:
        event_date = result["event_date"]
        end_time = event_date + datetime.timedelta(hours=1)

        google_event_id = create_event(
            summary=title,
            start_time=event_date,
            end_time=end_time
        )

        insert_event(
            email_text=title,
            label="Reminder",
            start_time=event_date,
            end_time=end_time,
            google_event_id=google_event_id
        )

        print("✅ Event updated successfully.")




from calendar_service import get_unread_emails, mark_as_read
from classifier import process_email, extract_title

emails = get_unread_emails()

for email in emails:

    sender_email = email["sender"]
    email_text = email["body"]

    print("Processing email from:", sender_email)

    result = process_email(email_text)

    if result["is_reminder"] and result["event_date"]:
        # your create/update logic here

    # Mark email as processed
    #mark_as_read(email["id"])'''

sender_email = "client@example.com"

email_text = """
Project Review Meeting is moved to next Friday at 10 PM.
"""

from database import (
    create_table,
    insert_event,
    get_event_by_sender,
    delete_event_from_db
)
from calendar_service import create_event, delete_event
from classifier import process_email, extract_title
import datetime

create_table()

result = process_email(email_text)

if result["is_reminder"] and result["event_date"]:

    title = extract_title(email_text)

    # 🔥 Check for reschedule
    if "moved" in email_text.lower() or "reschedule" in email_text.lower():

        existing = get_event_by_sender(sender_email)

        if existing:
            db_id, google_event_id = existing

            delete_event(google_event_id)
            delete_event_from_db(db_id)

            print("Old event deleted based on sender email")

    # Create new event
    event_date = result["event_date"]
    end_time = event_date + datetime.timedelta(hours=1)

    google_event_id = create_event(
        summary=title,
        start_time=event_date,
        end_time=end_time
    )

    insert_event(
        sender_email=sender_email,
        event_title=title,
        start_time=event_date,
        end_time=end_time,
        google_event_id=google_event_id
    )

    print("✅ Event created/updated successfully.")
    #mark_as_read(email["id"])


