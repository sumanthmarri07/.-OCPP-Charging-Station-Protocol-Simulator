import streamlit as st
import pandas as pd
import sqlite3

st.title("OCPP Charging Station Simulator")
st.markdown("**EV Charging Infrastructure Project**")

conn = sqlite3.connect('ocpp_log.db')
df = pd.read_sql_query("SELECT * FROM transactions ORDER BY timestamp DESC", conn)
st.dataframe(df, use_container_width=True)

st.success("✅ Station Online | Charging Session Active")
