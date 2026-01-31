import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="DISHA-GovAI", layout="wide")

st.title("🏛️ DISHA-GovAI Dashboard")
st.subheader("Cold Storage Infrastructure – AIKosh Dataset (2019–20)")

API_URL = "http://127.0.0.1:8000/cold-storage"

# Fetch data from backend
response = requests.get(API_URL)
data = response.json()

df = pd.DataFrame(data)

# =======================
# KPI SECTION
# =======================
total_capacity = df["metric_value"].sum()
avg_capacity = df["metric_value"].mean()
max_capacity = df["metric_value"].max()

col1, col2, col3 = st.columns(3)

col1.metric("Total Cold Storage Capacity (Tonnes)", f"{int(total_capacity)}")
col2.metric("Average Capacity per Taluk", f"{int(avg_capacity)}")
col3.metric("Highest Capacity (Single Taluk)", f"{int(max_capacity)}")

st.divider()

# =======================
# BAR CHART
# =======================
st.subheader("Cold Storage Capacity by Taluk")

st.bar_chart(
    df.set_index("geo_name")["metric_value"]
)

# =======================
# DATA TABLE
# =======================
st.subheader("Raw Data (AIKosh)")

st.dataframe(df)

# =======================
# GOVERNANCE INSIGHTS
# =======================
st.subheader("📌 Governance Insights")

lowest = df.sort_values("metric_value").iloc[0]
highest = df.sort_values("metric_value", ascending=False).iloc[0]

st.markdown(f"""
- **Taluk with lowest cold storage capacity:** `{lowest['geo_name']}`  
- **Taluk with highest cold storage capacity:** `{highest['geo_name']}`  
- **Policy Insight:** Taluks with lower cold storage capacity are at higher risk of post-harvest losses and should be prioritized for infrastructure investment or subsidy programs.
""")
