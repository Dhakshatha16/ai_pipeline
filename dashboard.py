import streamlit as st
import pandas as pd
import mysql.connector

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="AI Image Detection Monitoring",
    layout="wide"
)

st.title("📊 AI Image Detection - Monitoring Dashboard")

# -------------------------
# Database Connection
# -------------------------
@st.cache_data
def load_data():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="detect_ai"
    )

    query = """
    SELECT 
        m.image_id,
        m.width,
        m.height,
        m.format,
        m.file_size,
        p.prediction,
        p.confidence,
        p.prediction_time
    FROM metadata m
    JOIN predictions p 
    ON m.image_id = p.image_id
    """

    df = pd.read_sql(query, conn)
    conn.close()
    return df


df = load_data()

# Convert datetime
df["prediction_time"] = pd.to_datetime(df["prediction_time"])

# -------------------------
# Sidebar Filters
# -------------------------
st.sidebar.header("Filters")

prediction_type = st.sidebar.selectbox(
    "Select Prediction Type",
    ["All"] + list(df["prediction"].unique())
)

confidence_threshold = st.sidebar.slider(
    "Minimum Confidence",
    min_value=0.0,
    max_value=1.0,
    value=0.5
)

# Apply Filters
filtered_df = df.copy()

if prediction_type != "All":
    filtered_df = filtered_df[filtered_df["prediction"] == prediction_type]

filtered_df = filtered_df[
    filtered_df["confidence"] >= confidence_threshold
]

# -------------------------
# Metrics
# -------------------------
total_images = df.shape[0]
ai_count = df[df["prediction"] == "AI Generated"].shape[0]
real_count = df[df["prediction"] == "Real"].shape[0]
avg_confidence = round(df["confidence"].mean(), 2)

low_confidence_count = df[df["confidence"] < 0.4].shape[0]

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Images", total_images)
col2.metric("AI Generated", ai_count)
col3.metric("Real Images", real_count)
col4.metric("Avg Confidence", avg_confidence)
col5.metric("Low Confidence (<0.4)", low_confidence_count)

st.divider()

# -------------------------
# Confidence Distribution
# -------------------------
st.subheader("📈 Confidence Distribution")
st.bar_chart(df["confidence"])

# -------------------------
# Prediction Trend Over Time
# -------------------------
st.subheader("⏳ Prediction Trend Over Time")

trend_df = df.groupby(
    df["prediction_time"].dt.hour
)["image_id"].count()

st.line_chart(trend_df)

# -------------------------
# Recent Predictions Table
# -------------------------
st.subheader("📋 Recent Predictions")

st.dataframe(
    filtered_df.sort_values(
        by="prediction_time",
        ascending=False
    ).head(20)
)

# -------------------------
# Download Button
# -------------------------
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "⬇ Download Filtered Data",
    csv,
    "filtered_predictions.csv",
    "text/csv"
)
