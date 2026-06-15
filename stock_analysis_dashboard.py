import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("NIFTY50_all.csv")

stock = st.selectbox(
    "Select Stock",
    sorted(df['Symbol'].unique())
)

stock_df = df[df['Symbol']==stock]

fig = px.line(
    stock_df,
    x='Date',
    y='Close',
    title=f"{stock} Price Trend"
)

st.plotly_chart(fig)

fig2 = px.bar(
    stock_df.tail(100),
    x='Date',
    y='Volume',
    title='Volume Trend'
)

st.plotly_chart(fig2)

st.dataframe(stock_df.tail(20))
