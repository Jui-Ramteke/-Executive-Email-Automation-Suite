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
import re

from modules.db_manager import create_tables

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="Contact Management",
    page_icon="👥",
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

def fetch_contacts():

    conn = get_connection()

    df = pd.read_sql_query(
        "SELECT * FROM contacts",
        conn
    )

    conn.close()

    return df

# -----------------------------------------

def add_contact(name, email):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO contacts (name, email)
        VALUES (?, ?)
        """,
        (name, email)
    )

    conn.commit()

    conn.close()

# -----------------------------------------

def delete_contact(contact_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM contacts WHERE id=?",
        (contact_id,)
    )

    conn.commit()

    conn.close()

# =========================================
# EMAIL VALIDATION
# =========================================

def valid_email(email):

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    return re.match(pattern, email)

# =========================================
# HEADER
# =========================================

st.title(
    "👥 Enterprise Contact Management"
)

st.markdown("""
Manage business contacts, upload bulk data,
export customer records and organize communication workflows.
""")

st.markdown("---")

# =========================================
# KPI SECTION
# =========================================

contacts_df = fetch_contacts()

total_contacts = len(contacts_df)

gmail_contacts = len(
    contacts_df[
        contacts_df["email"].str.contains(
            "@gmail.com",
            case=False,
            na=False
        )
    ]
)

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "👥 Total Contacts",
        total_contacts
    )

with col2:

    st.metric(
        "📧 Gmail Contacts",
        gmail_contacts
    )

with col3:

    st.metric(
        "📂 Database Records",
        total_contacts
    )

st.markdown("")

# =========================================
# ADD CONTACT FORM
# =========================================

st.subheader(
    "➕ Add New Contact"
)

with st.form("add_contact_form"):

    col1, col2 = st.columns(2)

    with col1:

        name = st.text_input(
            "Full Name"
        )

    with col2:

        email = st.text_input(
            "Email Address"
        )

    submitted = st.form_submit_button(
        "Add Contact"
    )

    if submitted:

        if not name or not email:

            st.error(
                "Please fill all fields."
            )

        elif not valid_email(email):

            st.error(
                "Invalid email address."
            )

        else:

            existing = contacts_df[
                contacts_df["email"] == email
            ]

            if not existing.empty:

                st.warning(
                    "Contact already exists."
                )

            else:

                add_contact(name, email)

                st.success(
                    "Contact added successfully!"
                )

                st.rerun()

st.markdown("---")

# =========================================
# CSV UPLOAD
# =========================================

st.subheader(
    "📤 Bulk Upload Contacts"
)

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    try:

        csv_df = pd.read_csv(uploaded_file)

        required_columns = ["name", "email"]

        if all(
            column in csv_df.columns
            for column in required_columns
        ):

            conn = get_connection()

            csv_df.to_sql(
                "contacts",
                conn,
                if_exists="append",
                index=False
            )

            conn.close()

            st.success(
                "CSV uploaded successfully!"
            )

            st.dataframe(
                csv_df,
                use_container_width=True
            )

        else:

            st.error(
                "CSV must contain name and email columns."
            )

    except Exception as e:

        st.error(
            f"Upload Failed: {e}"
        )

st.markdown("---")

# =========================================
# SEARCH SECTION
# =========================================

st.subheader(
    "🔍 Search Contacts"
)

search = st.text_input(
    "Search by name or email"
)

filtered_df = contacts_df.copy()

if search:

    filtered_df = contacts_df[
        contacts_df["name"].str.contains(
            search,
            case=False,
            na=False
        )
        |
        contacts_df["email"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

# =========================================
# CONTACT TABLE
# =========================================

st.subheader(
    "📋 Contact Directory"
)

st.dataframe(
    filtered_df,
    use_container_width=True
)

st.markdown("")

# =========================================
# DELETE CONTACT
# =========================================

st.subheader(
    "🗑 Delete Contact"
)

if not contacts_df.empty:

    contact_options = {

        f"{row['name']} ({row['email']})": row['id']

        for _, row in contacts_df.iterrows()
    }

    selected_contact = st.selectbox(
        "Select Contact",
        options=list(contact_options.keys())
    )

    if st.button(
        "Delete Selected Contact"
    ):

        contact_id = contact_options[
            selected_contact
        ]

        delete_contact(contact_id)

        st.success(
            "Contact deleted successfully!"
        )

        st.rerun()

else:

    st.info(
        "No contacts available."
    )

st.markdown("---")

# =========================================
# EXPORT CSV
# =========================================

st.subheader(
    "📥 Export Contacts"
)

csv_export = contacts_df.to_csv(
    index=False
).encode('utf-8')

st.download_button(

    label="Download Contacts CSV",

    data=csv_export,

    file_name="contacts_export.csv",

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
Enterprise Contact Management System
</div>
""", unsafe_allow_html=True)