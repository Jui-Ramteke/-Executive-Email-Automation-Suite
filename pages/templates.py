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

import streamlit as st
import sqlite3
import pandas as pd

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="Template Manager",
    page_icon="📝",
    layout="wide"
)

# =========================================
# LOAD CSS
# =========================================

def load_css():

    with open("assets/styles.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# =========================================
# DATABASE
# =========================================

DB_NAME = "database/email_system.db"

def get_connection():

    return sqlite3.connect(DB_NAME)

# =========================================
# CREATE TABLE
# =========================================

conn = get_connection()

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS templates (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    template_name TEXT,

    subject TEXT,

    body TEXT
)

""")

conn.commit()

conn.close()

# =========================================
# DATABASE FUNCTIONS
# =========================================

def fetch_templates():

    conn = get_connection()

    df = pd.read_sql_query(
        "SELECT * FROM templates",
        conn
    )

    conn.close()

    return df

def add_template(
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

def delete_template(template_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM templates WHERE id=?",
        (template_id,)
    )

    conn.commit()

    conn.close()

# =========================================
# HERO SECTION
# =========================================

st.markdown(
    """
<div class="hero-section">

<div class="hero-title">
📝 Enterprise Template Manager
</div>

<div class="hero-text">
Create reusable professional email templates
for enterprise workflow automation.
</div>

</div>
""",
    unsafe_allow_html=True
)

# =========================================
# CREATE TEMPLATE
# =========================================

st.subheader(
    "➕ Create New Template"
)

with st.container():

    st.markdown(
        '<div class="glass-card">',
        unsafe_allow_html=True
    )

    with st.form("template_form"):

        template_name = st.text_input(
            "Template Name"
        )

        subject = st.text_input(
            "Email Subject"
        )

        body = st.text_area(
            "Template Body",
            height=300
        )

        submitted = st.form_submit_button(
            "Save Template"
        )

        if submitted:

            if (
                template_name
                and subject
                and body
            ):

                add_template(
                    template_name,
                    subject,
                    body
                )

                st.success(
                    "Template created successfully!"
                )

                st.rerun()

            else:

                st.error(
                    "Please fill all fields."
                )

    st.markdown(
        '</div>',
        unsafe_allow_html=True
    )

st.markdown("---")

# =========================================
# TEMPLATE EXAMPLES
# =========================================

st.subheader(
    "✨ Professional Template Examples"
)

col1, col2 = st.columns(2)

with col1:

    st.info(
        "📅 Meeting Reminder Template"
    )

    st.code(
"""
Hello {{name}},

This is a reminder regarding:

Event:
{{event}}

Date:
{{date}}

Time:
{{time}}

Priority:
{{priority}}

Regards,
Executive Automation Suite
"""
    )

with col2:

    st.success(
        "💳 Payment Reminder Template"
    )

    st.code(
"""
Hello {{name}},

Your payment reminder for:

{{event}}

is scheduled on:

{{date}}

Please complete the payment before the deadline.

Regards,
Finance Operations Team
"""
    )

st.markdown("---")

# =========================================
# SEARCH
# =========================================

st.subheader(
    "🔍 Search Templates"
)

search = st.text_input(
    "Search by template name"
)

templates_df = fetch_templates()

if search:

    templates_df = templates_df[
        templates_df[
            "template_name"
        ].str.contains(
            search,
            case=False,
            na=False
        )
    ]

# =========================================
# TEMPLATE TABLE
# =========================================

st.subheader(
    "📋 Saved Templates"
)

if not templates_df.empty:

    st.dataframe(
        templates_df,
        use_container_width=True
    )

else:

    st.info(
        "No templates found."
    )

st.markdown("---")

# =========================================
# DELETE TEMPLATE
# =========================================

st.subheader(
    "🗑️ Delete Template"
)

if not templates_df.empty:

    template_ids = templates_df[
        "id"
    ].tolist()

    selected_template = st.selectbox(
        "Select Template ID",
        template_ids
    )

    if st.button(
        "Delete Selected Template"
    ):

        delete_template(
            selected_template
        )

        st.success(
            "Template deleted successfully!"
        )

        st.rerun()

else:

    st.warning(
        "No templates available."
    )

st.markdown("---")

# =========================================
# TEMPLATE ANALYTICS
# =========================================

st.subheader(
    "📊 Template Statistics"
)

m1, m2, m3 = st.columns(3)

with m1:

    st.metric(
        "Total Templates",
        len(templates_df)
    )

with m2:

    st.metric(
        "Reusable Workflows",
        "Active"
    )

with m3:

    st.metric(
        "Automation Ready",
        "Yes"
    )

st.markdown("---")

# =========================================
# FOOTER
# =========================================

st.markdown(
    """
<div style='
text-align:center;
padding:20px;
color:#94A3B8;
'>
Enterprise Template Automation System
</div>
""",
    unsafe_allow_html=True
)