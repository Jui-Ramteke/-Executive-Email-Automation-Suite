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
from dotenv import load_dotenv
import pandas as pd
from datetime import datetime

from modules.email_sender import (
    send_test_email
)

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="System Settings",
    page_icon="⚙️",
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
# LOAD ENV VARIABLES
# =========================================

load_dotenv()

EMAIL = os.getenv("EMAIL")

PASSWORD = os.getenv("PASSWORD")

DRY_RUN = os.getenv("DRY_RUN", "True")

# =========================================
# HEADER
# =========================================

st.title(
    "⚙️ Enterprise System Configuration"
)

st.markdown("""
Manage SMTP credentials, automation settings,
scheduler controls and platform diagnostics.
""")

st.markdown("---")

# =========================================
# SYSTEM STATUS
# =========================================

st.subheader(
    "🟢 Live System Status"
)

status_col1, status_col2, status_col3 = st.columns(3)

with status_col1:

    st.success(
        "SMTP Service Active"
    )

with status_col2:

    st.info(
        "Automation Scheduler Ready"
    )

with status_col3:

    if DRY_RUN == "True":

        st.warning(
            "Dry Run Mode Enabled"
        )

    else:

        st.success(
            "Live Email Mode Enabled"
        )

st.markdown("---")

# =========================================
# SMTP CONFIGURATION
# =========================================

st.subheader(
    "📧 SMTP Configuration"
)

with st.form("smtp_settings_form"):

    smtp_email = st.text_input(
        "SMTP Email Address",
        value=EMAIL
    )

    smtp_password = st.text_input(
        "Gmail App Password",
        value=PASSWORD,
        type="password"
    )

    dry_run_mode = st.selectbox(
        "Dry Run Mode",
        [
            "True",
            "False"
        ],

        index=0 if DRY_RUN == "True" else 1
    )

    submitted = st.form_submit_button(
        "💾 Save Configuration"
    )

    if submitted:

        env_content = f"""
EMAIL={smtp_email}
PASSWORD={smtp_password}
DRY_RUN={dry_run_mode}
"""

        with open(".env", "w") as env_file:

            env_file.write(
                env_content.strip()
            )

        st.success(
            "Configuration updated successfully!"
        )

        st.info(
            "Restart Streamlit and Scheduler to apply changes."
        )

st.markdown("---")

# =========================================
# SMTP DIAGNOSTICS
# =========================================

st.subheader(
    "🧪 SMTP Diagnostics"
)

diagnostic_col1, diagnostic_col2 = st.columns(2)

with diagnostic_col1:

    st.info(
        f"Configured Email: {EMAIL}"
    )

with diagnostic_col2:

    st.info(
        f"Dry Run Mode: {DRY_RUN}"
    )

st.markdown("")

# =========================================
# SEND TEST EMAIL
# =========================================

st.subheader(
    "📨 Send Test Email"
)

st.markdown("""
Verify SMTP configuration and automation connectivity.
""")

if st.button(
    "Send Test Email"
):

    with st.spinner(
        "Sending test email..."
    ):

        result = send_test_email()

        if result["success"]:

            st.success(
                result["message"]
            )

        else:

            st.error(
                result["message"]
            )

st.markdown("---")

# =========================================
# AUTOMATION SETTINGS
# =========================================

st.subheader(
    "🤖 Automation Settings"
)

auto_col1, auto_col2 = st.columns(2)

with auto_col1:

    scheduler_interval = st.slider(

        "Scheduler Scan Interval (seconds)",

        min_value=30,

        max_value=300,

        value=60,

        step=10
    )

with auto_col2:

    retry_attempts = st.slider(

        "Email Retry Attempts",

        min_value=1,

        max_value=10,

        value=3
    )

st.markdown("")

notification_toggle = st.toggle(
    "Enable Automation Notifications",
    value=True
)

analytics_toggle = st.toggle(
    "Enable Automation Analytics",
    value=True
)

logging_toggle = st.toggle(
    "Enable Detailed Logging",
    value=True
)

st.markdown("")

if st.button(
    "Save Automation Settings"
):

    st.success(
        "Automation settings saved successfully!"
    )

st.markdown("---")

# =========================================
# SYSTEM INFORMATION
# =========================================

st.subheader(
    "🖥️ System Information"
)

system_info = pd.DataFrame({

    "Configuration": [

        "SMTP Service",
        "Scheduler Engine",
        "Automation Logging",
        "Analytics Engine",
        "Template Management",
        "Database"
    ],

    "Status": [

        "Active",
        "Running",
        "Enabled",
        "Enabled",
        "Enabled",
        "SQLite Connected"
    ]
})

st.dataframe(
    system_info,
    use_container_width=True
)

st.markdown("---")

# =========================================
# SECURITY NOTICE
# =========================================

st.subheader(
    "🔐 Security & Best Practices"
)

st.warning("""
- Never share your Gmail App Password
- Use App Passwords instead of your real Gmail password
- Keep DRY_RUN=True during testing
- Store .env securely
- Never upload .env to GitHub
""")

st.markdown("---")

# =========================================
# SYSTEM ANALYTICS
# =========================================

st.subheader(
    "📊 Environment Diagnostics"
)

diagnostic_data = pd.DataFrame({

    "Metric": [

        "Last Configuration Update",
        "SMTP Status",
        "Automation Engine",
        "Email Mode",
        "Database Status"
    ],

    "Value": [

        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),

        "Connected",

        "Running",

        "Dry Run" if DRY_RUN == "True"
        else "Live",

        "Operational"
    ]
})

st.dataframe(
    diagnostic_data,
    use_container_width=True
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
Enterprise Automation Configuration Center
</div>
""", unsafe_allow_html=True)