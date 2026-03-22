import streamlit as st
import duckdb
import pandas as pd

con = duckdb.connect("data/warehouse/churn.db")

st.title("📊 Telecom Churn Dashboard")

# TILE 1 — Distribuição categórica
df_churn = con.execute("""
    SELECT Churn, COUNT(*) as total
    FROM churn_clean
    GROUP BY Churn
""").df()

st.subheader("Churn Distribution")
st.bar_chart(df_churn.set_index("Churn"))

# TILE 2 — Evolução temporal (simulada por tenure)
df_time = con.execute("""
    SELECT tenure, COUNT(*) as total
    FROM churn_clean
    GROUP BY tenure
    ORDER BY tenure
""").df()

st.subheader("Customer Lifetime Analysis")
st.line_chart(df_time.set_index("tenure"))

# TILE 3 — Churn por Gênero
df_gender = con.execute("""
    SELECT gender, Churn, COUNT(*) as total
    FROM churn_clean
    GROUP BY gender, Churn
""").df()

st.subheader("Demographic Analysis")
pivot = df_gender.pivot(index="gender", columns="Churn", values="total")
st.bar_chart(pivot)

# TILE 4 — Distribuição de Charges
df_charges = con.execute("""
    SELECT MonthlyCharges, Churn
    FROM churn_clean
""").df()

st.subheader("Revenue Behavior (Charges Analysis)")
st.line_chart(df_charges.groupby("MonthlyCharges").size())
