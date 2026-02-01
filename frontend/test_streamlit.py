import streamlit as st
from datetime import date

st.set_page_config(layout="wide")

st.title("STATE TEST")

selected_date = st.date_input(
    "Select date",
    date(2024, 8, 1),
    key="test_date"
)

st.write("Date value:", selected_date)

categories = ["Rent", "Food", "Shopping", "Entertainment", "Other"]

data = [
    {"amount": 1227, "category": "Rent", "notes": "Monthly rent"},
    {"amount": 300, "category": "Food", "notes": "Groceries"}
]

st.divider()

for i, exp in enumerate(data):
    c1, c2, c3 = st.columns(3)

    with c1:
        st.number_input(
            "Amount",
            value=exp["amount"],
            key=f"t_amt_{selected_date}_{i}"
        )

    with c2:
        st.selectbox(
            "Category",
            categories,
            index=categories.index(exp["category"]),
            key=f"t_cat_{selected_date}_{i}"
        )

    with c3:
        st.text_input(
            "Notes",
            value=exp["notes"],
            key=f"t_note_{selected_date}_{i}"
        )
