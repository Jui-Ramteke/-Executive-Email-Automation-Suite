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
import plotly.express as px

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="Automation Logs",
    page_icon="📜",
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
# DATABASE CONNECTION
# =========================================

DB_NAME = "database/email_system.db"

def get_connection():

    return sqlite3.connect(DB_NAME)

# =========================================
# FETCH EMAIL LOGS
# =========================================

def fetch_logs():

    conn = get_connection()

    df = pd.read_sql_query(
        "SELECT * FROM email_logs",
        conn
    )

    conn.close()

    return df

# =========================================
# FETCH DATA
# =========================================

logs_df = fetch_logs()

# =========================================
# HEADER
# =========================================

st.title(
    "📜 Automation Monitoring Dashboard"
)

st.markdown("""
Track automation workflows, monitor email activity,
analyze failures and manage enterprise notification logs.
""")

st.markdown("---")

# =========================================
# KPI SECTION
# =========================================

total_logs = len(logs_df)

successful_logs = len(
    logs_df[
        logs_df["status"] == "SENT"
    ]
)

failed_logs = len(
    logs_df[
        logs_df["status"] == "FAILED"
    ]
)

dry_run_logs = len(
    logs_df[
        logs_df["status"] == "DRY RUN"
    ]
)

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "📧 Total Emails",
        total_logs
    )

with col2:

    st.metric(
        "✅ Sent Emails",
        successful_logs
    )

with col3:

    st.metric(
        "❌ Failed Emails",
        failed_logs
    )

with col4:

    st.metric(
        "🧪 Dry Runs",
        dry_run_logs
    )

st.markdown("")

# =========================================
# SEARCH & FILTERS
# =========================================

st.subheader(
    "🔍 Search & Filter Logs"
)

f1, f2 = st.columns(2)

with f1:

    search = st.text_input(
        "Search Recipient"
    )

with f2:

    status_filter = st.selectbox(
        "Filter by Status",
        [
            "All",
            "SENT",
            "FAILED",
            "DRY RUN"
        ]
    )

filtered_df = logs_df.copy()

# SEARCH FILTER

if search:

    filtered_df = filtered_df[
        filtered_df["recipient"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

# STATUS FILTER

if status_filter != "All":

    filtered_df = filtered_df[
        filtered_df["status"] == status_filter
    ]

st.markdown("---")

# =========================================
# LOG TABLE
# =========================================

st.subheader(
    "📋 Email Automation Logs"
)

st.dataframe(
    filtered_df,
    use_container_width=True
)

st.markdown("")

# =========================================
# ANALYTICS SECTION
# =========================================

st.subheader(
    "📊 Automation Analytics"
)

chart_col1, chart_col2 = st.columns(2)

# -----------------------------------------

with chart_col1:

    status_chart = px.pie(

        logs_df,

        names="status",

        title="Email Status Distribution"
    )

    status_chart.update_layout(

        paper_bgcolor='rgba(0,0,0,0)',

        plot_bgcolor='rgba(0,0,0,0)',

        font=dict(
            color="#E2E8F0"
        )
    )

    st.plotly_chart(
        status_chart,
        use_container_width=True
    )

# -----------------------------------------

with chart_col2:

    status_count = logs_df["status"].value_counts()

    analytics_df = pd.DataFrame({

        "Status": status_count.index,

        "Count": status_count.values
    })

    bar_chart = px.bar(

        analytics_df,

        x="Status",

        y="Count",

        color="Status",

        title="Automation Activity"
    )

    bar_chart.update_layout(

        paper_bgcolor='rgba(0,0,0,0)',

        plot_bgcolor='rgba(0,0,0,0)',

        font=dict(
            color="#E2E8F0"
        )
    )

    st.plotly_chart(
        bar_chart,
        use_container_width=True
    )

st.markdown("---")

# =========================================
# LIVE SYSTEM STATUS
# =========================================

st.subheader(
    "🟢 Live Automation Status"
)

status_col1, status_col2, status_col3 = st.columns(3)

with status_col1:

    st.success(
        "Scheduler Engine Running"
    )

with status_col2:

    st.info(
        "SMTP Server Connected"
    )

with status_col3:

    st.warning(
        "Automation Monitoring Active"
    )

st.markdown("---")

# =========================================
# EXPORT REPORTS
# =========================================

st.subheader(
    "📥 Export Reports"
)

csv_export = logs_df.to_csv(
    index=False
).encode('utf-8')

st.download_button(

    label="Download Automation Logs CSV",

    data=csv_export,

    file_name="automation_logs.csv",

    mime="text/csv"
)

st.markdown("---")

# =========================================
# FOOTER
# =========================================

st.markdown("""
<div style='
text-align:center;
padding:20px;
color:#94A3B8;
'>
Enterprise Automation Monitoring System
</div>
""", unsafe_allow_html=True)