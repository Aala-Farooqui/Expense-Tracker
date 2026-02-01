import streamlit as st
from datetime import datetime
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://localhost:8000"

def analytics_tab_ByCategory():
    # 2 columns for start and end dates
    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1))

    with col2:
        end_date = st.date_input("End Date", datetime(2024, 8, 5))

    # Button to fetch analytics
    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }

        response = requests.post(f"{API_URL}/analytics/", json=payload)
        response = response.json()

        # Prepare DataFrame
        data = {
            "Category": list(response.keys()),
            "Total": [response[category]["total"] for category in response],
            "Percentage": [response[category]["percentage"] for category in response]
        }

        df = pd.DataFrame(data)
        df_sorted = df.sort_values(by="Percentage", ascending=False)

        # Plotly bar chart for dark theme
        fig = px.bar(
            df_sorted,
            x="Category",
            y="Percentage",
            text="Percentage",
            color="Percentage",
            color_continuous_scale=["#00ffff", "#00cccc"],  # teal gradient
        )
        fig.update_layout(
            plot_bgcolor="#1e1e2f",
            paper_bgcolor="#1e1e2f",
            font_color="white",
            yaxis_title="Percentage (%)",
            margin=dict(t=30, b=30, l=0, r=0)
        )
        fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside")

        # Show chart
        st.plotly_chart(fig, use_container_width=True)

        # Format totals for table
        df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)
        df_sorted["Percentage"] = df_sorted["Percentage"].map("{:.2f}".format)

        st.table(df_sorted)
