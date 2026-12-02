import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="European Bank Churn Analytics", layout="wide")
st.title("🏦 Customer Segmentation & Churn Analytics in European Banking")


# Load cleaned dataset
@st.cache_data
def load_data():
  return pd.read_csv("cleaned_bank_data.csv")


df = load_data()

# --- SIDEBAR FILTERS ---
st.sidebar.header("🔍 Filter Customer Segments")
geo_filter = st.sidebar.multiselect(
    "Geography",
    options=df["Geography"].unique(),
    default=df["Geography"].unique(),
)
age_filter = st.sidebar.multiselect(
    "Age Segment",
    options=df["Age_Segment"].unique(),
    default=df["Age_Segment"].unique(),
)
bal_filter = st.sidebar.multiselect(
    "Balance Segment",
    options=df["Balance_Segment"].unique(),
    default=df["Balance_Segment"].unique(),
)
active_filter = st.sidebar.radio(
    "Member Activity Status", ["All", "Active (1)", "Inactive (0)"]
)

# Apply filters
filtered_df = df[
    (df["Geography"].isin(geo_filter))
    & (df["Age_Segment"].isin(age_filter))
    & (df["Balance_Segment"].isin(bal_filter))
]
if active_filter == "Active (1)":
  filtered_df = filtered_df[filtered_df["IsActiveMember"] == 1]
elif active_filter == "Inactive (0)":
  filtered_df = filtered_df[filtered_df["IsActiveMember"] == 0]

# --- TOP KPI METRICS ---
st.subheader("📊 Executive Churn Summary")
k1, k2, k3, k4 = st.columns(4)

total_cust = len(filtered_df)
churn_rate = (filtered_df["Exited"].mean() * 100) if total_cust > 0 else 0
balance_risk = filtered_df[filtered_df["Exited"] == 1]["Balance"].sum()
high_val_df = filtered_df[
    filtered_df["Balance_Segment"] == "High Balance (>100k)"
]
high_val_churn = (
    (high_val_df["Exited"].mean() * 100) if len(high_val_df) > 0 else 0
)

k1.metric("Total Customers", f"{total_cust:,}")
k2.metric("Overall Churn Rate", f"{churn_rate:.2f}%")
k3.metric("High-Value Churn Ratio", f"{high_val_churn:.2f}%")
k4.metric("Balance at Risk (€)", f"€{balance_risk:,.0f}")

st.divider()

# --- TABS FOR CORE MODULES ---
tab1, tab2, tab3 = st.tabs([
    "🌍 Geography & Demographics",
    "⏳ Age & Tenure Dynamics",
    "💎 High-Value Customer Explorer",
])

with tab1:
  c1, c2 = st.columns(2)
  with c1:
    st.markdown("**Churn Rate (%) by Country**")
    geo_data = (
        filtered_df.groupby("Geography", as_index=False)["Exited"].mean()
    )
    geo_data["Exited"] *= 100
    fig1 = px.bar(
        geo_data,
        x="Geography",
        y="Exited",
        color="Geography",
        text_auto=".1f",
        labels={"Exited": "Churn Rate (%)"},
    )
    st.plotly_chart(fig1, use_container_width=True)
  with c2:
    st.markdown("**Churn Rate (%) by Gender & Country**")
    gen_data = (
        filtered_df.groupby(["Geography", "Gender"], as_index=False)["Exited"]
        .mean()
    )
    gen_data["Exited"] *= 100
    fig2 = px.bar(
        gen_data,
        x="Geography",
        y="Exited",
        color="Gender",
        barmode="group",
        text_auto=".1f",
        labels={"Exited": "Churn Rate (%)"},
    )
    st.plotly_chart(fig2, use_container_width=True)

with tab2:
  c3, c4 = st.columns(2)
  with c3:
    st.markdown("**Churn Rate (%) by Age Group**")
    age_data = (
        filtered_df.groupby("Age_Segment", as_index=False)["Exited"].mean()
    )
    age_data["Exited"] *= 100
    fig3 = px.bar(
        age_data,
        x="Age_Segment",
        y="Exited",
        color="Age_Segment",
        text_auto=".1f",
        labels={"Exited": "Churn Rate (%)"},
    )
    st.plotly_chart(fig3, use_container_width=True)
  with c4:
    st.markdown("**Churn Rate (%) by Tenure Group**")
    ten_data = (
        filtered_df.groupby("Tenure_Group", as_index=False)["Exited"].mean()
    )
    ten_data["Exited"] *= 100
    fig4 = px.line(
        ten_data,
        x="Tenure_Group",
        y="Exited",
        markers=True,
        labels={"Exited": "Churn Rate (%)"},
    )
    st.plotly_chart(fig4, use_container_width=True)

with tab3:
  st.markdown("**Account Balance vs. Estimated Salary (Churned vs. Retained)**")
  fig5 = px.scatter(
      filtered_df,
      x="EstimatedSalary",
      y="Balance",
      color=filtered_df["Exited"].map({0: "Retained", 1: "Churned"}),
      opacity=0.6,
      labels={"color": "Status"},
  )
  st.plotly_chart(fig5, use_container_width=True)

  st.markdown("**Top 20 High-Balance Churned Customers**")
  churned_hv = (
      filtered_df[filtered_df["Exited"] == 1]
      .sort_values(by="Balance", ascending=False)
      .head(20)
  )
