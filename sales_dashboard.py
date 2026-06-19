import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Sales & Revenue Analysis Dashboard")

UPLOAD_PATH = "uploaded_sales_data.csv"

# -------------------------------
# SAVE FILE PERMANENTLY
# -------------------------------
uploaded_file = st.file_uploader("Upload Excel or CSV File", type=["csv", "xlsx"])

if uploaded_file is not None:
    with open(UPLOAD_PATH, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("File saved permanently!")

# -------------------------------
# LOAD FILE EVERY TIME APP RUNS
# -------------------------------
if os.path.exists(UPLOAD_PATH):
    df = pd.read_csv(UPLOAD_PATH)

    st.success("Loaded saved file automatically")

    st.subheader("📂 Dataset Preview")
    st.dataframe(df)

    df.columns = df.columns.str.strip()

    if all(col in df.columns for col in ["Date", "Product", "Sales", "Revenue"]):

        df["Date"] = pd.to_datetime(df["Date"])

        # Filters
        st.sidebar.header("Filters")
        products = st.sidebar.multiselect(
            "Select Product",
            df["Product"].unique(),
            default=df["Product"].unique()
        )

        filtered_df = df[df["Product"].isin(products)]

        # KPIs
        st.subheader("📌 Key Metrics")
        col1, col2, col3 = st.columns(3)

        col1.metric("Total Sales", filtered_df["Sales"].sum())
        col2.metric("Total Revenue", f"₹{filtered_df['Revenue'].sum():,.2f}")
        col3.metric("Average Revenue", f"₹{filtered_df['Revenue'].mean():,.2f}")

        st.markdown("---")

        st.bar_chart(filtered_df.groupby("Product")["Revenue"].sum())

    else:
        st.error("CSV must contain: Date, Product, Sales, Revenue")

else:
    st.info("⬆ Upload file once — it will be saved and reused automatically")