import pandas as pd
import streamlit as st

# --- Streamlit Page Setup ---
st.set_page_config(page_title="🍽️ Restaurant Order & Sales Dashboard", layout="centered")

st.title("🍴 Restaurant Order & Sales Dashboard")
st.write("Enter a day (e.g., Monday) to view the restaurant's orders and profit for that day.")

# --- Load Data ---
@st.cache_data
def load_data():
    df = pd.read_csv("data/restaurant_sales.csv")
    return df

df = load_data()

# --- User Input ---
day = st.text_input("Enter day of the week (e.g., Monday):", "").capitalize()

# --- Filter Data ---
if day:
    if day in df["Day"].unique():
        filtered_df = df[df["Day"] == day]
        st.subheader(f"🍽️ Orders for {day}")
        st.dataframe(filtered_df)

        # --- Calculate Profit ---
        total_profit = filtered_df["Profit"].sum()
        st.success(f"💰 Total Profit on {day}: ${total_profit:,.2f}")
    else:
        st.error("❌ Invalid day. Please enter a valid weekday (e.g., Monday, Tuesday, ...).")
else:
    st.info("👆 Please enter a day to see order details and profit.")

# --- Display Summary ---
st.write("### 📊 Summary of All Days")
summary = df.groupby("Day")["Profit"].sum().reset_index()
st.bar_chart(data=summary, x="Day", y="Profit")

st.caption("Built with ❤️ using Streamlit and Pandas")
