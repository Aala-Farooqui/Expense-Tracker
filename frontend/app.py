import streamlit as st
from datetime import datetime
from add_update_ui import add_update_tab
from analytics_ui_byCategory import analytics_tab_ByCategory
from analytics_ui_byMonth import analytics_by_month_tab

import utils.transport
import utils.session
# 1️⃣ Page config and CSS
st.set_page_config(page_title="Expense Tracking System", layout="wide")

st.markdown("""
<style>
body, .stApp {
    background-color: #1e1e2f;
    color: #ffffff;
    font-family: Arial, sans-serif;
}

h1 {
    color: #ff6f61;
    font-size: 48px;
    text-align: center;
    margin-bottom: 30px;
    font-weight: bold;
}

.stButton > button {
    background-color: #ff6f61;
    color: white;
    font-weight: bold;
    border-radius: 10px;
    padding: 10px 25px;
}

.stButton > button:hover {
    background-color: #ff856f;
}

input[type=number],
input[type=text] {
    background-color: #2c2c3e !important;
    color: white !important;
    border-radius: 8px;
    padding: 8px;
}

/* ✅ SAFE selectbox styling */
[data-baseweb="select"] {
    background-color: #2c2c3e !important;
    color: white !important;
    border-radius: 8px;
}

.stForm {
    background-color: #2a2a3a;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0px 0px 15px #000000;
}
</style>
""", unsafe_allow_html=True)



# 2️⃣ Big header at top
st.title("Expense Tracking System")

# 3️⃣ Tabs
tabs = st.tabs(["Add/Update", "Analytics By Category", "Analytics By Month"])

with tabs[0]:
    add_update_tab()

with tabs[1]:
    analytics_tab_ByCategory()

with tabs[2]:
    analytics_by_month_tab()
