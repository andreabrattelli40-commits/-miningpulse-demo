import streamlit as st
import pandas as pd
import json
import os

st.set_page_config(page_title="MiningPulse – Demo", layout="wide")
st.title("MiningPulse – Critical Threshold Demo")

RESULTS_CSV = "predictions_with_threshold.csv"
META_JSON = "sp_nft_001.json"

if not os.path.exists(RESULTS_CSV):
    st.error(f"Results CSV not found: {RESULTS_CSV}")
    st.stop()
if not os.path.exists(META_JSON):
    st.error(f"Metadata JSON not found: {META_JSON}")
    st.stop()

df = pd.read_csv(RESULTS_CSV)
with open(META_JSON) as f:
    metadata = json.load(f)

st.subheader("Predictions vs Critical Threshold")
cols = []
if "value" in df.columns: cols.append("value")
if "critical_threshold" in df.columns: cols.append("critical_threshold")
if cols:
    st.line_chart(df[cols])
else:
    st.warning("Columns 'value' and 'critical_threshold' not found in CSV.")

st.subheader("SP-NFT Metadata")
st.json(metadata)

st.subheader("Raw Results Preview")
st.dataframe(df.tail(10))