import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# -------------------------------
# Title and Description
# -------------------------------
st.title("📊 Business Sales Dashboard")
st.subheader("Analyze monthly sales data interactively!")

# -------------------------------
# Sample Data
# -------------------------------
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
sales = np.random.randint(5000, 20000, size=12) # generate 12 random number from 5000 to 200000
expenses = np.random.randint(3000, 15000, size=12) # generate 12 random number from 3000 to 150000

data = pd.DataFrame({"Month": months,"Sales": sales,"Expenses": expenses}) # dataframe give a table

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("Options")
selected_months = st.sidebar.multiselect("Select Months", months,
                                         default=months) # months selected will be store at selected_months
show_expenses = st.sidebar.checkbox("Show Expenses", value=True) # show the checkbox (Default True) # tick box

# Filter data
Month_summary = data[data["Month"].isin(selected_months)]

# -------------------------------
# Display Data Table
# -------------------------------
st.subheader("Month summary")
st.dataframe(Month_summary)

# -------------------------------
# Interactive Chart
# -------------------------------
st.subheader("Sales Chart")
fig, ax = plt.subplots()
ax.plot(Month_summary["Month"], Month_summary["Sales"],
        marker='o', label="Sales")
if show_expenses:
    ax.plot(Month_summary["Month"], Month_summary["Expenses"],
            marker='o', label="Expenses")
ax.set_title("Monthly Performance")
ax.set_xlabel("Month")
ax.set_ylabel("Amount ($)")
ax.legend()
st.pyplot(fig) # fig is the figure we set at line 47 

# -------------------------------
# KPI Metrics
# -------------------------------
st.subheader("Key Metrics")
col1, col2, col3,col4 = st.columns(4) # create 4 column
col1.metric("Total Sales", f"${Month_summary['Sales'].sum():,.0f}") # "Sales" is a data column 
col2.metric("Total Expenses", f"${Month_summary['Expenses'].sum():,.0f}")
col3.metric("Fixed Cost","$20000")
col4.metric("Profit", f"${(Month_summary['Sales'].sum() - Month_summary['Expenses'].sum()):,.0f}")
