import streamlit as st
import pandas as pd

# --- 1. Custom Background & Title Styling ---
st.markdown(
    """
    <style>
    /* Main app background */
    [data-testid="stAppViewContainer"] {
        background-color: #FFF8F0; /* Warm cream background */
    }
    
    /* Left sidebar background */
    [data-testid="stSidebar"] {
        background-color: #FFE8D6; /* Soft peach sidebar */
    }
    </style>

    <h1 style='
        color: #FF4B4B;
        font-family: "Georgia", serif;
        font-style: italic;
        font-weight: 800;
        font-size: 65px;
    '>
        🍔 Foodzo
    </h1>
    """,
    unsafe_allow_html=True
)

#Subtitle
#st.subheader("🏠 Home")
st.info("🏠 **Home**")

# Read CSV
df = pd.read_csv("dataset.csv")


# Display
if st.sidebar.button("Dataset", icon="🛠️"):
    st.write(df)


# Missing values
if st.sidebar.button("Missing values", icon="📊"):
    st.header("Missing Values")
    missing_values = df.isnull().sum()
    st.write(missing_values)


# Total Missing
if st.sidebar.button("Total Missing values", icon="🔍"):
    st.header("Total Missing Values")
    total_missing_values = df.isnull().sum().sum()
    st.write(total_missing_values)


# Display records with missing ratings
if st.sidebar.button("Missing Records", icon="🔢"):
    st.header("Missing Records")
    missing_records = df[df["Rating"].isnull()]
    st.write(missing_records)


# Filling the values
if st.sidebar.button("Filling the values", icon="⚠️"):
    st.header("Filling Records")
    df["Rating"] = df["Rating"].fillna(0)
    st.write(df)


