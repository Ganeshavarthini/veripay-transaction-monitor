import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

conn = sqlite3.connect("veripay.db")

st.title("Veripay Transaction Dashboard")

# Load data
df = pd.read_sql_query("SELECT * FROM transactions", conn)
df["timestamp"] = pd.to_datetime(df["timestamp"], format='mixed', utc=True)
df["date"] = df["timestamp"].dt.date
df["hour"] = df["timestamp"].dt.hour

# KPI metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Transactions", len(df))
col2.metric("Total Revenue", f"₹{df['amount'].sum():,.0f}")
col3.metric("Success Rate", f"{(df['status']=='SUCCESS').mean()*100:.1f}%")

st.divider()

# Daily revenue trend
daily = df.groupby("date")["amount"].sum().reset_index()
fig1 = px.line(daily, x="date", y="amount", title="Daily Revenue Trend")
st.plotly_chart(fig1)

# Success vs Failure
status_counts = df["status"].value_counts().reset_index()
fig2 = px.pie(status_counts, names="status", values="count", title="Transaction Status")
st.plotly_chart(fig2)

# Peak hours
hourly = df.groupby("hour")["amount"].count().reset_index()
hourly.columns = ["hour", "transactions"]
fig3 = px.bar(hourly, x="hour", y="transactions", title="Peak Transaction Hours")
st.plotly_chart(fig3)

# Top transactions
st.subheader("Top Transactions")
st.dataframe(df[["doc_id", "amount", "status", "timestamp"]].sort_values("amount", ascending=False))

conn.close()