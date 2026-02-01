import streamlit as st
from datetime import datetime
import requests
import pandas as pd
import plotly.express as px
import calendar

API_URL = "http://localhost:8000"

def analytics_by_month_tab():
    # 2 columns for start and end dates
    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1), key="month_start")

    with col2:
        end_date = st.date_input("End Date", datetime(2024, 12, 31), key="month_end")

    # Button to fetch analytics
    if st.button("Get Monthly Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }

        response = requests.post(f"{API_URL}/analytics/monthly/", json=payload)
        response = response.json()

        # Prepare data for DataFrame
        data = {
            "Month": list(response.keys()),
            "Total": [response[month]["total"] for month in response]
        }

        df = pd.DataFrame(data)
        df = df.sort_values(by="Month")

        # Convert to "Month Year" format
        df["Month"] = df["Month"].apply(
            lambda x: calendar.month_name[int(x.split("-")[1])] + " " + x.split("-")[0]
        )

        # Plotly bar chart with teal gradient
        fig = px.bar(
            df,
            x="Month",
            y="Total",
            text="Total",
            color="Total",
            color_continuous_scale=["#00ffff", "#00cccc"],  # teal gradient
        )
        fig.update_layout(
            plot_bgcolor="#1e1e2f",    # plot area background
            paper_bgcolor="#1e1e2f",   # figure background
            font_color="white",
            yaxis_title="Total Expense",
            margin=dict(t=30, b=30, l=0, r=0)
        )
        fig.update_traces(texttemplate="%{text:.2f}", textposition="outside")

        # Show chart
        st.plotly_chart(fig, use_container_width=True)

        # Format totals for table
        df["Total"] = df["Total"].map("{:.2f}".format)
        st.table(df)
