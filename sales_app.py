import streamlit as st
import pandas as pd

# App Setup
st.title("Simple Sales Summary")
st.subheader("Local Interactive Dashboard")

# Dataset
data = {
    "Product": ["Wireless Mouse", "Mechanical Keyboard", "USB-C Hub", "27-inch Monitor", "Office Chair"],
    "Category": ["Electronics", "Electronics", "Accessories", "Electronics", "Furniture"],
    "Sales": [250, 480, 150, 1200, 350]
}
df = pd.DataFrame(data)

# Sidebar
st.sidebar.header("Filter Options")
categories = ["All"] + list(df["Category"].unique())
selected_category = st.sidebar.selectbox("Select a Category:", categories)

# Logic
if selected_category == "All":
    filtered_df = df
else:
    filtered_df = df[df["Category"] == selected_category]

# Display
st.dataframe(filtered_df)
st.line_chart(filtered_df.set_index("Product")["Sales"])
