import sqlite3
from datetime import datetime

DB_NAME = "database/email_system.db"

# =========================================
# DATABASE CONNECTION
# =========================================

def get_connection():

    return sqlite3.connect(DB_NAME)

# =========================================
# CREATE TEMPLATE
# =========================================

def create_template(
    template_name,
    subject,
    body
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO templates (
            template_name,
            subject,
            body
        )

        VALUES (?, ?, ?)
        """,

        (
            template_name,
            subject,
            body
        )
    )

    conn.commit()

    conn.close()

    return {
        "success": True,
        "message": "Template created successfully."
    }

# =========================================
# FETCH ALL TEMPLATES
# =========================================

def fetch_templates():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM templates"
    )

    templates = cursor.fetchall()

    conn.close()

    return templates

# =========================================
# FETCH TEMPLATE BY ID
# =========================================

def fetch_template_by_id(
    template_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM templates

        WHERE id=?
        """,

        (template_id,)
    )

    template = cursor.fetchone()

    conn.close()

    return template

# =========================================
# FETCH TEMPLATE BY NAME
# =========================================

def fetch_template_by_name(
    template_name
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM templates

        WHERE template_name=?
        """,

        (template_name,)
    )

    template = cursor.fetchone()

    conn.close()

    return template

# =========================================
# UPDATE TEMPLATE
# =========================================

def update_template(
    template_id,
    template_name,
    subject,
    body
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE templates

        SET
            template_name=?,
            subject=?,
            body=?

        WHERE id=?
        """,

        (
            template_name,
            subject,
            body,
            template_id
        )
    )

    conn.commit()

    conn.close()

    return {
        "success": True,
        "message": "Template updated successfully."
    }

# =========================================
# DELETE TEMPLATE
# =========================================

def delete_template(
    template_id
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM templates

        WHERE id=?
        """,

        (template_id,)
    )

    conn.commit()

    conn.close()

    return {
        "success": True,
        "message": "Template deleted successfully."
    }

# =========================================
# DYNAMIC VARIABLE ENGINE
# =========================================

def render_template(
    body,
    variables
):

    rendered_body = body

    for key, value in variables.items():

        placeholder = f"{{{{{key}}}}}"

        rendered_body = rendered_body.replace(
            placeholder,
            str(value)
        )

    return rendered_body

# =========================================
# DEFAULT TEMPLATES
# =========================================

def create_default_templates():

    existing_templates = fetch_templates()

    if existing_templates:

        return

    # =====================================
    # MEETING REMINDER TEMPLATE
    # =====================================

    create_template(

        template_name="Meeting Reminder",

        subject="Reminder: Upcoming Meeting",

        body="""
Hello {{name}},

This is a reminder regarding your upcoming meeting.

Meeting Title:
{{event}}

Date:
{{date}}

Time:
{{time}}

Please ensure your availability.

Regards,
Executive Email Automation Suite
"""
    )

    # =====================================
    # PAYMENT REMINDER TEMPLATE
    # =====================================

    create_template(

        template_name="Payment Reminder",

        subject="Payment Reminder Notification",

        body="""
Hello {{name}},

This is a reminder regarding your pending payment.

Payment Details:
{{event}}

Due Date:
{{date}}

Please complete the payment before the deadline.

Regards,
Executive Email Automation Suite
"""
    )

    # =====================================
    # TASK REMINDER TEMPLATE
    # =====================================

    create_template(

        template_name="Task Reminder",

        subject="Task Reminder",

        body="""
Hello {{name}},

This is a reminder for the following task:

Task:
{{event}}

Scheduled Date:
{{date}}

Priority:
{{priority}}

Please complete the task on time.

Regards,
Executive Email Automation Suite
"""
    )

# =========================================
# TEMPLATE ANALYTICS
# =========================================

def template_statistics():

    templates = fetch_templates()

    total_templates = len(templates)

    return {

        "total_templates": total_templates,

        "last_updated": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }