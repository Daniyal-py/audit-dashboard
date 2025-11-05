import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Internal Audit Dashboard", layout="wide")

st.title("📊 Internal Audit Dashboard")

# === Sample data ===
data = {
    "Audit Area": [
        "Procurement", "HR", "Finance", "IT", "Operations",
        "Compliance", "Projects", "Branch Audit"
    ],
    "Findings": [12, 5, 9, 7, 11, 4, 8, 10],
    "High Risk": [4, 1, 3, 2, 4, 0, 1, 3],
    "Medium Risk": [6, 3, 4, 3, 5, 3, 5, 5],
    "Low Risk": [2, 1, 2, 2, 2, 1, 2, 2],
    "Status": [
        "In Progress", "Closed", "In Progress", "Open",
        "Closed", "Closed", "Open", "In Progress"
    ]
}
df = pd.DataFrame(data)

# === Filters ===
st.sidebar.header("🔍 Filter options")
status_filter = st.sidebar.multiselect("Select Audit Status", df["Status"].unique(), default=df["Status"].unique())

filtered_df = df[df["Status"].isin(status_filter)]

# === Charts ===
col1, col2 = st.columns(2)

with col1:
    fig1 = px.bar(
        filtered_df,
        x="Audit Area",
        y="Findings",
        color="Status",
        text="Findings",
        title="Audit Findings by Area"
    )
    st.plotly_chart(fig1, width="stretch")

with col2:
    risk_data = filtered_df.melt(
        id_vars="Audit Area",
        value_vars=["High Risk", "Medium Risk", "Low Risk"],
        var_name="Risk Level",
        value_name="Count"
    )
    fig2 = px.bar(
        risk_data,
        x="Audit Area",
        y="Count",
        color="Risk Level",
        barmode="stack",
        title="Risk Breakdown by Audit Area"
    )
    st.plotly_chart(fig2, width="stretch")

st.markdown("---")
st.dataframe(filtered_df, use_container_width=True)

st.success("✅ Dashboard loaded successfully!")