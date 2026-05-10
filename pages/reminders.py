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
from datetime import date, time
import plotly.express as px

from modules.db_manager import create_tables

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="Reminder Management",
    page_icon="⏰",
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
# CREATE TABLES
# =========================================

create_tables()

DB_NAME = "database/email_system.db"

# =========================================
# DATABASE FUNCTIONS
# =========================================

def get_connection():

    return sqlite3.connect(DB_NAME)

# -----------------------------------------

def fetch_reminders():

    conn = get_connection()

    df = pd.read_sql_query(
        "SELECT * FROM reminders",
        conn
    )

    conn.close()

    return df

# -----------------------------------------

def add_reminder(
    name,
    email,
    event,
    category,
    priority,
    reminder_date,
    reminder_time,
    status
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO reminders (
            name,
            email,
            event,
            category,
            priority,
            reminder_date,
            reminder_time,
            status
        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,

        (
            name,
            email,
            event,
            category,
            priority,
            reminder_date,
            reminder_time,
            status
        )
    )

    conn.commit()

    conn.close()

# -----------------------------------------

def delete_reminder(reminder_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM reminders WHERE id=?",
        (reminder_id,)
    )

    conn.commit()

    conn.close()

# =========================================
# HEADER
# =========================================

st.title(
    "⏰ Enterprise Reminder Management"
)

st.markdown("""
Manage reminder workflows, automate scheduling,
track productivity tasks and organize business notifications.
""")

st.markdown("---")

# =========================================
# FETCH DATA
# =========================================

reminders_df = fetch_reminders()

# =========================================
# KPI SECTION
# =========================================

total_reminders = len(reminders_df)

pending_tasks = len(
    reminders_df[
        reminders_df["status"] == "Pending"
    ]
)

high_priority = len(
    reminders_df[
        reminders_df["priority"] == "High"
    ]
)

completed_tasks = len(
    reminders_df[
        reminders_df["status"] == "Completed"
    ]
)

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "📋 Total Reminders",
        total_reminders
    )

with col2:

    st.metric(
        "⏳ Pending Tasks",
        pending_tasks
    )

with col3:

    st.metric(
        "🔥 High Priority",
        high_priority
    )

with col4:

    st.metric(
        "✅ Completed",
        completed_tasks
    )

st.markdown("")

# =========================================
# CREATE REMINDER
# =========================================

st.subheader(
    "➕ Schedule New Reminder"
)

with st.form("reminder_form"):

    col1, col2 = st.columns(2)

    with col1:

        name = st.text_input(
            "Recipient Name"
        )

        email = st.text_input(
            "Recipient Email"
        )

        event = st.text_input(
            "Event / Reminder Title"
        )

        category = st.selectbox(
            "Category",
            [
                "Meeting",
                "Payment",
                "Webinar",
                "Task",
                "HR",
                "Client Follow-up"
            ]
        )

    with col2:

        priority = st.selectbox(
            "Priority Level",
            [
                "Low",
                "Medium",
                "High",
                "Urgent"
            ]
        )

        reminder_date = st.date_input(
            "Reminder Date",
            value=date.today()
        )

        reminder_time = st.time_input(
            "Reminder Time",
            value=time(9, 0)
        )

        status = st.selectbox(
            "Status",
            [
                "Pending",
                "Scheduled",
                "Completed",
                "Failed"
            ]
        )

    submitted = st.form_submit_button(
        "📅 Schedule Reminder"
    )

    if submitted:

        if not name or not email or not event:

            st.error(
                "Please fill all required fields."
            )

        else:

            add_reminder(
                name,
                email,
                event,
                category,
                priority,
                str(reminder_date),
                str(reminder_time),
                status
            )

            st.success(
                "Reminder scheduled successfully!"
            )

            st.rerun()

st.markdown("---")

# =========================================
# FILTER SECTION
# =========================================

st.subheader(
    "🔍 Filter & Search Reminders"
)

f1, f2, f3 = st.columns(3)

with f1:

    search = st.text_input(
        "Search Reminder"
    )

with f2:

    priority_filter = st.selectbox(
        "Filter by Priority",
        [
            "All",
            "Low",
            "Medium",
            "High",
            "Urgent"
        ]
    )

with f3:

    status_filter = st.selectbox(
        "Filter by Status",
        [
            "All",
            "Pending",
            "Scheduled",
            "Completed",
            "Failed"
        ]
    )

filtered_df = reminders_df.copy()

# SEARCH FILTER

if search:

    filtered_df = filtered_df[
        filtered_df["event"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

# PRIORITY FILTER

if priority_filter != "All":

    filtered_df = filtered_df[
        filtered_df["priority"] == priority_filter
    ]

# STATUS FILTER

if status_filter != "All":

    filtered_df = filtered_df[
        filtered_df["status"] == status_filter
    ]

st.markdown("---")

# =========================================
# REMINDER TABLE
# =========================================

st.subheader(
    "📋 Scheduled Reminder Directory"
)

st.dataframe(
    filtered_df,
    use_container_width=True
)

st.markdown("")

# =========================================
# DELETE REMINDER
# =========================================

st.subheader(
    "🗑 Delete Reminder"
)

if not reminders_df.empty:

    reminder_options = {

        f"{row['event']} ({row['name']})": row['id']

        for _, row in reminders_df.iterrows()
    }

    selected_reminder = st.selectbox(
        "Select Reminder",
        options=list(reminder_options.keys())
    )

    if st.button(
        "Delete Selected Reminder"
    ):

        reminder_id = reminder_options[
            selected_reminder
        ]

        delete_reminder(reminder_id)

        st.success(
            "Reminder deleted successfully!"
        )

        st.rerun()

else:

    st.info(
        "No reminders available."
    )

st.markdown("---")

# =========================================
# ANALYTICS SECTION
# =========================================

# =====================================================
# REMINDER ANALYTICS
# =====================================================

st.subheader("📊 Reminder Analytics")

if not reminders_df.empty:

    chart1, chart2 = st.columns(2)

    # =================================================
    # PRIORITY DISTRIBUTION
    # =================================================

    with chart1:

        priority_counts = (
            reminders_df["priority"]
            .value_counts()
            .reset_index()
        )

        priority_counts.columns = [
            "Priority",
            "Count"
        ]

        priority_fig = px.pie(
            priority_counts,
            names="Priority",
            values="Count",
            hole=0.55,
            template="plotly_dark",
            title="Priority Distribution"
        )

        priority_fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(
            priority_fig,
            use_container_width=True
        )

    # =================================================
    # STATUS DISTRIBUTION
    # =================================================

    with chart2:

        status_fig = px.histogram(
            reminders_df,
            x="status",
            color="status",
            template="plotly_dark",
            title="Reminder Status Distribution"
        )

        status_fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(
            status_fig,
            use_container_width=True
        )

else:

    st.info(
        "No reminder data available for analytics yet."
    )

# =========================================
# EXPORT SECTION
# =========================================

st.subheader(
    "📥 Export Reminder Reports"
)

csv_export = reminders_df.to_csv(
    index=False
).encode('utf-8')

st.download_button(

    label="Download Reminder CSV",

    data=csv_export,

    file_name="reminder_report.csv",

    mime="text/csv"
)

# =========================================
# FOOTER
# =========================================

st.markdown("""
<div style='
text-align:center;
padding:20px;
color:#94A3B8;
'>
Enterprise Reminder Scheduling System
</div>
""", unsafe_allow_html=True)