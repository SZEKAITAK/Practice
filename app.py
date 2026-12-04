# Step 1: Install Streamlit (run in terminal: pip install streamlit)

# Step 2: Import Necessary Libraries
import streamlit as st
import numpy as np
import pandas as pd

st.title("Retail Business Dashboard")
st.header("Manager Input Section")
st.write("Please enter the monthly sales target and select the region")
st.number_input("Enter Monthly Sales Target (in USD)",min_value = 0, value = 50000)
st.sidebar.selectbox("Select Region",["North","South","West","East"])
if st.button("Submit"):
    st.write("Submitted Successfully!")
