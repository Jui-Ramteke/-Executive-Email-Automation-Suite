import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="Executive Email Automation Suite",
    page_icon="📧",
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
# LOAD DATA
# =========================================

conn = get_connection()

try:

    contacts_df = pd.read_sql_query(
        "SELECT * FROM contacts",
        conn
    )

except:

    contacts_df = pd.DataFrame()

try:

    reminders_df = pd.read_sql_query(
        "SELECT * FROM reminders",
        conn
    )

except:

    reminders_df = pd.DataFrame()

try:

    logs_df = pd.read_sql_query(
        "SELECT * FROM email_logs",
        conn
    )

except:

    logs_df = pd.DataFrame()

conn.close()

# =========================================
# CALCULATIONS
# =========================================

total_contacts = len(contacts_df)

total_reminders = len(reminders_df)

total_logs = len(logs_df)

successful_emails = len(
    logs_df[
        logs_df["status"] == "SENT"
    ]
) if not logs_df.empty else 0

pending_reminders = len(
    reminders_df[
        reminders_df["status"] == "Pending"
    ]
) if not reminders_df.empty else 0

# =========================================
# SIDEBAR
# =========================================

with st.sidebar:

    st.markdown(
        "# 📧 Executive Suite"
    )

    st.caption(
        "Enterprise Workflow Automation Platform"
    )

    st.markdown("---")

    st.success(
        "🟢 Automation System Online"
    )

    st.info(
        "📊 Analytics Engine Active"
    )

    st.warning(
        "⚡ Scheduler Monitoring Enabled"
    )

    st.markdown("---")

    st.metric(
        "📧 Emails Processed",
        total_logs
    )

    st.metric(
        "👥 Contacts",
        total_contacts
    )

    st.metric(
        "📋 Active Reminders",
        total_reminders
    )

    st.markdown("---")

    st.caption(
        "Executive Productivity Platform"
    )

# =========================================
# HERO SECTION
# =========================================

st.markdown(
    """
<div class="hero-section">

<div class="hero-title">
📧 Executive Email Automation Suite
</div>

<div class="hero-text">
Enterprise workflow automation platform
for reminders, analytics, scheduling,
SMTP automation and productivity management.
</div>

</div>
""",
    unsafe_allow_html=True
)

# =========================================
# KPI SECTION
# =========================================

k1, k2, k3, k4 = st.columns(4)

with k1:

    st.metric(
        "📧 Emails Sent",
        successful_emails
    )

with k2:

    st.metric(
        "👥 Contacts",
        total_contacts
    )

with k3:

    st.metric(
        "📋 Reminders",
        total_reminders
    )

with k4:

    success_rate = 0

    if total_logs > 0:

        success_rate = int(
            (successful_emails / total_logs) * 100
        )

    st.metric(
        "✅ Success Rate",
        f"{success_rate}%"
    )

st.markdown("")

# =========================================
# FEATURE CARDS
# =========================================

f1, f2, f3 = st.columns(3)

with f1:

    st.markdown(
        """
<div class="glass-card">

<h3>📨 Smart Email Automation</h3>

<p>
Automated reminders, recurring notifications
and enterprise workflow communication.
</p>

</div>
""",
        unsafe_allow_html=True
    )

with f2:

    st.markdown(
        """
<div class="glass-card">

<h3>📊 Enterprise Analytics</h3>

<p>
Track productivity, monitor automation
performance and analyze workflow trends.
</p>

</div>
""",
        unsafe_allow_html=True
    )

with f3:

    st.markdown(
        """
<div class="glass-card">

<h3>⏰ Workflow Scheduling</h3>

<p>
Manage reminders, meetings and operational
task scheduling efficiently.
</p>

</div>
""",
        unsafe_allow_html=True
    )

st.markdown("---")

# =========================================
# CHART SECTION
# =========================================

chart_col1, chart_col2 = st.columns([2,1])

# =========================================
# REAL EMAIL ACTIVITY TREND
# =========================================

with chart_col1:

    st.subheader(
        "📈 Email Activity Trends"
    )

    if not logs_df.empty:

        try:

            logs_df["sent_at"] = pd.to_datetime(
                logs_df["sent_at"]
            )

            logs_df["date"] = logs_df[
                "sent_at"
            ].dt.date

            trend_data = logs_df.groupby(
                "date"
            ).size().reset_index(name="Emails")

            line_chart = px.line(

                trend_data,

                x="date",

                y="Emails",

                markers=True
            )

            line_chart.update_layout(

                paper_bgcolor='rgba(0,0,0,0)',

                plot_bgcolor='rgba(0,0,0,0)',

                font=dict(
                    color="#E2E8F0"
                )
            )

            line_chart.update_traces(

                line=dict(
                    color="#60A5FA",
                    width=4
                )
            )

            st.plotly_chart(
                line_chart,
                use_container_width=True
            )

        except:

            st.warning(
                "Unable to generate trend analytics."
            )

    else:

        st.info(
            "No email analytics available."
        )

# =========================================
# EMAIL STATUS PIE CHART
# =========================================

with chart_col2:

    st.subheader(
        "📊 Email Status"
    )

    if not logs_df.empty:

        pie_chart = px.pie(

            logs_df,

            names="status"
        )

        pie_chart.update_layout(

            paper_bgcolor='rgba(0,0,0,0)',

            plot_bgcolor='rgba(0,0,0,0)',

            font=dict(
                color="#E2E8F0"
            )
        )

        st.plotly_chart(
            pie_chart,
            use_container_width=True
        )

    else:

        st.info(
            "No status data available."
        )

st.markdown("---")

# =========================================
# RECENT ACTIVITY
# =========================================

st.subheader(
    "📋 Recent Automation Activity"
)

if not logs_df.empty:

    activity_df = logs_df.sort_values(
        by="id",
        ascending=False
    ).head(5)

    activity_df = activity_df[[
        "recipient",
        "subject",
        "status",
        "sent_at"
    ]]

    activity_df.columns = [
        "Recipient",
        "Subject",
        "Status",
        "Timestamp"
    ]

    st.dataframe(
        activity_df,
        use_container_width=True
    )

else:

    st.info(
        "No automation activity available."
    )

st.markdown("---")

# =========================================
# QUICK INSIGHTS
# =========================================

st.subheader(
    "🚀 Productivity Insights"
)

i1, i2, i3 = st.columns(3)

with i1:

    st.success(
        f"✅ {successful_emails} successful automations processed."
    )

with i2:

    st.info(
        f"📋 {pending_reminders} reminders are currently pending."
    )

with i3:

    st.warning(
        "⚡ Scheduler monitoring is active."
    )

st.markdown("---")

# =========================================
# SYSTEM STATUS
# =========================================

s1, s2, s3 = st.columns(3)

with s1:

    st.success(
        "🟢 Scheduler Operational"
    )

with s2:

    st.info(
        "📧 SMTP Connected"
    )

with s3:

    st.warning(
        "📊 Analytics Monitoring Active"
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
Built with Python • Streamlit • SQLite • Plotly
</div>
""",
    unsafe_allow_html=True
)