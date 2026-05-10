import sqlite3
import time
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            '..'
        )
    )
)
from datetime import datetime

from modules.email_sender import send_email

DB_NAME = "database/email_system.db"

# =========================================
# DATABASE CONNECTION
# =========================================

def get_connection():

    return sqlite3.connect(DB_NAME)

# =========================================
# FETCH PENDING REMINDERS
# =========================================

def fetch_pending_reminders():

    conn = get_connection()

    query = """
    SELECT * FROM reminders

    WHERE status IN ('Pending', 'Scheduled')
    """

    reminders_df = None

    try:

        import pandas as pd

        reminders_df = pd.read_sql_query(
            query,
            conn
        )

    except Exception as e:

        print(
            f"Database Error: {e}"
        )

    conn.close()

    return reminders_df

# =========================================
# UPDATE REMINDER STATUS
# =========================================

def update_reminder_status(
    reminder_id,
    status
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE reminders

        SET status=?

        WHERE id=?
        """,

        (
            status,
            reminder_id
        )
    )

    conn.commit()

    conn.close()

# =========================================
# CHECK IF REMINDER IS DUE
# =========================================

def is_reminder_due(
    reminder_date,
    reminder_time
):

    now = datetime.now()

    reminder_datetime = datetime.strptime(

        f"{reminder_date} {reminder_time}",

        "%Y-%m-%d %H:%M:%S"
    )

    return now >= reminder_datetime

# =========================================
# PROCESS REMINDERS
# =========================================

def process_reminders():

    reminders_df = fetch_pending_reminders()

    if reminders_df is None:

        print(
            "No reminders found."
        )

        return

    if reminders_df.empty:

        print(
            "No pending reminders."
        )

        return

    print(
        f"\nScanning {len(reminders_df)} reminders..."
    )

    for _, reminder in reminders_df.iterrows():

        try:

            reminder_id = reminder["id"]

            recipient_name = reminder["name"]

            recipient_email = reminder["email"]

            event = reminder["event"]

            category = reminder["category"]

            priority = reminder["priority"]

            reminder_date = reminder["reminder_date"]

            reminder_time = reminder["reminder_time"]

            status = reminder["status"]

            # =================================
            # CHECK DUE TIME
            # =================================

            if is_reminder_due(
                reminder_date,
                reminder_time
            ):

                print(
                    f"Processing Reminder ID {reminder_id}"
                )

                # EMAIL SUBJECT

                subject = f"""
                Reminder Notification: {event}
                """

                # EMAIL MESSAGE

                message = f"""
                This is a reminder regarding:

                Event: {event}

                Category: {category}

                Priority Level: {priority}

                Scheduled Date: {reminder_date}

                Scheduled Time: {reminder_time}

                Please take the required action.
                """

                # SEND EMAIL

                result = send_email(

                    recipient_email=recipient_email,

                    recipient_name=recipient_name,

                    subject=subject,

                    message=message
                )

                # UPDATE STATUS

                if result["success"]:

                    update_reminder_status(
                        reminder_id,
                        "Completed"
                    )

                    print(
                        f"Reminder {reminder_id} completed."
                    )

                else:

                    update_reminder_status(
                        reminder_id,
                        "Failed"
                    )

                    print(
                        f"Reminder {reminder_id} failed."
                    )

            else:

                print(
                    f"Reminder {reminder_id} not due yet."
                )

        except Exception as e:

            print(
                f"Scheduler Error: {e}"
            )

# =========================================
# CONTINUOUS SCHEDULER LOOP
# =========================================

def run_scheduler():

    print("""
========================================
EXECUTIVE EMAIL AUTOMATION SCHEDULER
========================================
""")

    print(
        "Scheduler Started Successfully..."
    )

    print(
        "Monitoring reminders continuously.\n"
    )

    while True:

        try:

            process_reminders()

            print(
                "\nWaiting 60 seconds...\n"
            )

            time.sleep(60)

        except KeyboardInterrupt:

            print(
                "\nScheduler stopped manually."
            )

            break

        except Exception as e:

            print(
                f"Critical Scheduler Error: {e}"
            )

            time.sleep(60)

# =========================================
# MAIN EXECUTION
# =========================================

if __name__ == "__main__":

    run_scheduler()