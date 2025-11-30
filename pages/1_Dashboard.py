import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

# LOGIN PROTECTION

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("You must be logged in to access the dashboard.")
    if st.button("Go to login page"):
        st.switch_page("Home.py")
    st.stop()

st.title("📊 Incident & Ticket Dashboard")
st.success(f"Welcome, **{st.session_state.username}**!")

# PATH TO YOUR CSV FILES

DATA_FOLDER = r"C:\Users\fa3na\OneDrive\Documents\CST 1510\Week08 Databases\DATA"

# These are the 3 CSV files you want to load
files = {
    "Cyber Incidents": "cyber_incidents.csv",
    "IT Tickets": "it_tickets.csv",
    "Datasets Metadata": "datasets_metadata.csv"
}

# SHOW EACH CSV FILE

for label, filename in files.items():
    file_path = os.path.join(DATA_FOLDER, filename)

    st.header(f"📄 {label}")

    try:
        df = pd.read_csv(file_path)

        # Basic info
        st.write(f"**Rows:** {len(df)}  |  **Columns:** {len(df.columns)}")

        # Data display
        with st.expander(f"🔍 View data for {label}"):
            st.dataframe(df, use_container_width=True)

        # Show simple charts (if numeric exists)
        numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()

        if len(numeric_cols) >= 1:
            st.subheader(f"📈 Numeric trend in {label}")
            st.line_chart(df[numeric_cols])
        else:
            st.info(f"No numeric columns available in {label} for charting.")

        st.divider()

    except Exception as e:
        st.error(f"Error loading {label}: {str(e)}")

# LOG OUT BUTTON

if st.button("Log out"):
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.switch_page("Home.py")
