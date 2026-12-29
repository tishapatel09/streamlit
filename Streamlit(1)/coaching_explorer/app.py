import streamlit as st
import pandas as pd

st.title("Coaching Data Explorer")

uploaded_file = st.file_uploader(
    "Upload Coaching CSV",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # Required columns
    required = {"batch", "attendance_pct", "fees_paid"}

    missing = required - set(df.columns)

    if missing:
        st.error(f"Missing required columns: {', '.join(sorted(missing))}")
        st.stop()

    st.subheader("Filter Students")

    batch = st.selectbox(
        "Select Batch",
        ["All", "Morning", "Evening", "Weekend"]
    )

    attendance = st.slider(
        "Minimum Attendance (%)",
        50, 100, 50
    )

    fees = st.radio(
        "Fees Paid",
        ["All", "Yes", "No"]
    )

    mask = df["attendance_pct"] >= attendance

    if batch != "All":
        mask = mask & (df["batch"] == batch)

    if fees != "All":
        mask = mask & (df["fees_paid"] == fees)

    filtered_df = df.loc[mask]

    st.subheader("Filtered Student Data")
    st.write(filtered_df)

    st.write(f"Showing {len(filtered_df)} of {len(df)} students")

else:
    st.info("Please upload a CSV file to explore the data.")