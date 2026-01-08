import streamlit as st
import pandas as pd
from optimization_engine import optimize_resources

# --------------------------------------------------
# Page configuration
# --------------------------------------------------
st.set_page_config(
    page_title="AI Hospital Resource Optimization",
    layout="wide"
)

st.title("AI Hospital Resource Optimization System")
st.caption("Operational Intelligence • Capacity Planning • What-If Simulation")

st.markdown("""
This system supports **hospital administrators and operations teams**
by optimizing the allocation of beds and staff under real-world constraints.
It enables proactive planning through **scenario simulation** and **priority-based recommendations**.
""")

# --------------------------------------------------
# Upload hospital data
# --------------------------------------------------
st.subheader("📂 Upload Hospital Resource Data")
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("🏥 Current Hospital Snapshot")
    st.dataframe(df, use_container_width=True)

    # --------------------------------------------------
    # What-if scenario simulation
    # --------------------------------------------------
    st.subheader("🔄 What-If Demand Surge Simulation")

    surge_percent = st.slider(
        "Increase projected daily admissions (%)",
        min_value=0,
        max_value=50,
        value=0,
        step=10
    )

    df_simulated = df.copy()
    df_simulated["Daily_Admissions"] = (
        df_simulated["Daily_Admissions"] * (1 + surge_percent / 100)
    ).round()

    # --------------------------------------------------
    # Optimization engine
    # --------------------------------------------------
    results = optimize_resources(df_simulated)
    result_df = pd.DataFrame(results)

    # --------------------------------------------------
    # Executive KPIs
    # --------------------------------------------------
    st.subheader("📊 Operational KPIs")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Wards", len(result_df))
    col2.metric(
        "Critical Priority",
        (result_df["Priority Level"] == "Critical Priority").sum()
    )
    col3.metric(
        "High Priority",
        (result_df["Priority Level"] == "High Priority").sum()
    )
    col4.metric(
        "Medium Priority",
        (result_df["Priority Level"] == "Medium Priority").sum()
    )

    # --------------------------------------------------
    # Priority distribution chart
    # --------------------------------------------------
    st.subheader("🚦 Priority Distribution")

    priority_chart = result_df["Priority Level"].value_counts().reset_index()
    priority_chart.columns = ["Priority Level", "Wards"]

    st.bar_chart(
        priority_chart.set_index("Priority Level"),
        use_container_width=True
    )

    # --------------------------------------------------
    # Decision intelligence panel
    # --------------------------------------------------
    st.subheader("🛠️ Optimization & Action Panel")
    st.write("Wards are prioritized based on urgency under the selected demand scenario.")

    display_cols = [
        "Ward",
        "Priority Level",
        "Projected Demand",
        "Bed Capacity",
        "Staff Available",
        "Recommended Action",
        "Operational Impact"
    ]

    st.dataframe(
        result_df.sort_values(
            by="Priority Level",
            ascending=True
        )[display_cols],
        use_container_width=True
    )

    # --------------------------------------------------
    # Download report
    # --------------------------------------------------
    st.download_button(
        label="⬇️ Download Optimization Decision Report",
        data=result_df.to_csv(index=False),
        file_name="hospital_resource_optimization_report.csv",
        mime="text/csv"
    )
