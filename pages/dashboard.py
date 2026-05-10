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
import pandas as pd
import plotly.express as px
import sqlite3

# ======================================
# PAGE CONFIG
# ======================================

st.set_page_config(
    page_title="Executive Dashboard",
    page_icon="📧",
    layout="wide"
)

# ======================================
# LOAD CSS
# ======================================

def load_css():

    with open("assets/styles.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# ======================================
# DATABASE
# ======================================

conn = sqlite3.connect(
    "database/email_system.db"
)

contacts_df = pd.read_sql_query(
    "SELECT * FROM contacts",
    conn
)

# ======================================
# DATA
# ======================================

email_stats = pd.DataFrame({

    "Day": [
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun"
    ],

    "Emails Sent": [
        120,
        180,
        140,
        220,
        170,
        90,
        200
    ]
})

status_data = pd.DataFrame({

    "Status": [
        "Sent",
        "Pending",
        "Failed"
    ],

    "Count": [
        540,
        34,
        12
    ]
})

activity_df = pd.DataFrame({

    "Time": [
        "10:30 AM",
        "11:15 AM",
        "12:40 PM",
        "2:10 PM",
        "4:20 PM"
    ],

    "Activity": [
        "Reminder email sent",
        "New contact added",
        "Meeting reminder scheduled",
        "SMTP verified",
        "Monthly report exported"
    ]
})

# ======================================
# HERO SECTION
# ======================================

st.title(
    "📧 Executive Email Automation Suite"
)

st.markdown("""
Enterprise workflow automation platform for reminders,
scheduling, analytics, SMTP automation
and productivity management.
""")

st.markdown("---")

# ======================================
# KPI SECTION
# ======================================

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "👥 Total Contacts",
        len(contacts_df)
    )

with col2:

    st.metric(
        "📨 Emails Sent",
        540
    )

with col3:

    st.metric(
        "❌ Failed Emails",
        12
    )

with col4:

    st.metric(
        "⏰ Pending Tasks",
        34
    )

st.markdown("")

# ======================================
# FEATURE CARDS
# ======================================

c1, c2, c3 = st.columns(3)

with c1:

    st.info(
        "📨 Smart Scheduling & Email Automation"
    )

with c2:

    st.success(
        "📊 Analytics & Productivity Monitoring"
    )

with c3:

    st.warning(
        "⏰ Reminder & Task Management"
    )

st.markdown("")

# ======================================
# CHARTS
# ======================================

left, right = st.columns([2,1])

with left:

    st.subheader(
        "📈 Weekly Email Activity"
    )

    fig = px.line(

        email_stats,

        x="Day",

        y="Emails Sent",

        markers=True
    )

    fig.update_layout(

        paper_bgcolor='rgba(0,0,0,0)',

        plot_bgcolor='rgba(0,0,0,0)',

        font=dict(
            color="#E2E8F0"
        )
    )

    fig.update_traces(

        line=dict(
            color="#60A5FA",
            width=4
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader(
        "📊 Email Status"
    )

    pie = px.pie(

        status_data,

        names="Status",

        values="Count",

        hole=0.65
    )

    pie.update_layout(

        paper_bgcolor='rgba(0,0,0,0)',

        plot_bgcolor='rgba(0,0,0,0)',

        font=dict(
            color="#E2E8F0"
        )
    )

    st.plotly_chart(
        pie,
        use_container_width=True
    )

# ======================================
# RECENT ACTIVITY
# ======================================

st.subheader(
    "📝 Recent Activity"
)

st.dataframe(
    activity_df,
    use_container_width=True
)

# ======================================
# FOOTER
# ======================================

st.caption(
    "Built with Python • Streamlit • SQLite • Plotly"
)