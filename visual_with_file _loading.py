import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# Page configuration
st.set_page_config(page_title="Flight Data Dashboard", layout="wide")

st.title("🛫 Airline Flights Data Visualization")

# Upload CSV file
uploaded_file = st.file_uploader("Upload your 'airlines_flights_data.csv' file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # Preview the data
    st.subheader("📋 Data Preview")
    st.dataframe(df.head())

    # Show data summary
    st.subheader("📊 Data Summary")
    st.write(df.describe(include='all'))

    # Separate numeric and categorical columns
    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
    categorical_cols = df.select_dtypes(include='object').columns.tolist()

    # Plot 1: Bar chart for categorical columns with ≤ 20 unique values
    for col in categorical_cols:
        if df[col].nunique() <= 20:
            counts = df[col].value_counts()
            st.subheader(f"📊 {col} Distribution")
            fig, ax = plt.subplots(figsize=(10, 5))
            ax.bar(counts.index, counts.values, color='skyblue', edgecolor='black')
            ax.set_xlabel(col)
            ax.set_ylabel("Count")
            ax.set_title(f"{col} Distribution")
            plt.xticks(rotation=45, ha='right')
            st.pyplot(fig)

    # Plot 2: Pie chart for Destination column if exists
    if "Destination" in df.columns:
        dest_counts = df["Destination"].value_counts()
        st.subheader("🧭 Flight Distribution by Destination")
        fig2, ax2 = plt.subplots(figsize=(8, 8))
        ax2.pie(dest_counts, labels=dest_counts.index, autopct='%1.1f%%', startangle=140)
        ax2.set_title("Flight Distribution by Destination")
        st.pyplot(fig2)

    # Plot 3: Line chart over time if a date column is present
    date_col = None
    for col in df.columns:
        if 'date' in col.lower():
            date_col = col
            break

    if date_col:
        st.subheader(f"📈 Flights Over Time ({date_col})")
        df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
        df_sorted = df.sort_values(by=date_col)
        flight_counts = df_sorted.groupby(date_col).size()
        fig3, ax3 = plt.subplots(figsize=(12, 6))
        ax3.plot(flight_counts.index, flight_counts.values, marker='o')
        ax3.set_xlabel("Date")
        ax3.set_ylabel("Number of Flights")
        ax3.set_title(f"Flights Over Time")
        ax3.grid(True)
        st.pyplot(fig3)

    # Plot 4: Scatter plot for first two numeric columns
    if len(numeric_cols) >= 2:
        x_col, y_col = numeric_cols[:2]
        st.subheader(f"📍 Scatter Plot: {x_col} vs {y_col}")
        fig4, ax4 = plt.subplots(figsize=(10, 6))
        ax4.scatter(df[x_col], df[y_col], alpha=0.6)
        ax4.set_xlabel(x_col)
        ax4.set_ylabel(y_col)
        ax4.set_title(f"Scatter Plot: {x_col} vs {y_col}")
        st.pyplot(fig4)

else:
    st.info("📂 Please upload the 'airlines_flights_data.csv' file to begin.")
