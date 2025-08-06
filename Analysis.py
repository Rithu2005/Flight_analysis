import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
file_path = 'airlines_flights_data.csv'  # Change if needed
df = pd.read_csv(file_path)

# Preview the data
print("Data Preview:")
print(df.head())

# Show data summary
print("\nData Summary:")
print(df.describe(include='all'))

# Ensure numeric columns are proper types
numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
categorical_cols = df.select_dtypes(include='object').columns.tolist()

# Plot 1: Bar chart for categorical columns with fewer unique values
for col in categorical_cols:
    if df[col].nunique() <= 20:
        counts = df[col].value_counts()
        plt.figure(figsize=(10, 5))
        plt.bar(counts.index, counts.values, color='skyblue', edgecolor='black')
        plt.title(f"{col} Distribution")
        plt.xlabel(col)
        plt.ylabel("Count")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()

# Plot 2: Pie chart for Destination column if exists
if "Destination" in df.columns:
    dest_counts = df["Destination"].value_counts()
    plt.figure(figsize=(8, 8))
    plt.pie(dest_counts, labels=dest_counts.index, autopct='%1.1f%%', startangle=140)
    plt.title("Flight Distribution by Destination")
    plt.show()

# Plot 3: Line chart over time if date column exists
date_col = None
for col in df.columns:
    if 'date' in col.lower():
        date_col = col
        break

if date_col:
    df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
    df_sorted = df.sort_values(by=date_col)
    flight_counts = df_sorted.groupby(date_col).size()
    plt.figure(figsize=(12, 6))
    plt.plot(flight_counts.index, flight_counts.values, marker='o')
    plt.title(f"Flights Over Time ({date_col})")
    plt.xlabel("Date")
    plt.ylabel("Number of Flights")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# Plot 4: Scatter plot for numeric columns (if at least 2 exist)
if len(numeric_cols) >= 2:
    x_col, y_col = numeric_cols[:2]
    plt.figure(figsize=(10, 6))
    plt.scatter(df[x_col], df[y_col], alpha=0.6)
    plt.title(f"Scatter Plot: {x_col} vs {y_col}")
    plt.xlabel(x_col)
    plt.ylabel(y_col)
    plt.tight_layout()
    plt.show()
