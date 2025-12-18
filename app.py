# app.py
import streamlit as st
import plotly.graph_objects as go
from data import get_stock_data, add_moving_averages

st.set_page_config(
    page_title="Indian Stock Market Dashboard",
    layout="wide"
)

st.title("📈 Indian Stock Market Dashboard")
st.write("Track NSE stocks with historical data and technical indicators.")

# ---------------- Sidebar ----------------
st.sidebar.header("Stock Selection")

symbol = st.sidebar.text_input(
    "Enter NSE Stock Symbol",
    value="TATAMOTORS.NS",
    help="Examples: RELIANCE.NS, TCS.NS, INFY.NS"
)

# ✅ Improvement 1: Normalize input
symbol = symbol.strip().upper()

period = st.sidebar.selectbox(
    "Select Time Period",
    options=["1mo", "3mo", "6mo", "1y", "2y"],
    index=3
)

load_btn = st.sidebar.button("Load Data")

# ---------------- Main Logic ----------------
if load_btn:
    with st.spinner("Fetching stock data..."):
        df = get_stock_data(symbol, period)

    if df is None or df.empty:
        st.error("❌ No data found. Please check the stock symbol.")
    else:
        df = add_moving_averages(df)

        # ---------------- Metrics ----------------
        col1, col2, col3 = st.columns(3)
        col1.metric("Latest Close", f"₹ {df['Close'].iloc[-1]:.2f}")
        col2.metric("High", f"₹ {df['High'].max():.2f}")
        col3.metric("Low", f"₹ {df['Low'].min():.2f}")

        # ---------------- Chart ----------------
        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=df["Date"],
                y=df["Close"],
                name="Close",
                line=dict(width=2)
            )
        )

        fig.add_trace(
            go.Scatter(
                x=df["Date"],
                y=df["MA20"],
                name="MA20"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=df["Date"],
                y=df["MA50"],
                name="MA50"
            )
        )

        fig.update_layout(
            title=f"{symbol} Price Chart",
            xaxis_title="Date",
            yaxis_title="Price (INR)",
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)

        # ---------------- Trend Insight ----------------
        st.subheader("📊 Trend Insight")

        if df["MA20"].iloc[-1] > df["MA50"].iloc[-1]:
            st.success("📈 Bullish Trend: MA20 is above MA50")
        else:
            st.warning("📉 Bearish Trend: MA20 is below MA50")

        # ---------------- Data Preview ----------------
        st.subheader("📄 Data Preview")
        st.dataframe(df.tail(10))

        # ---------------- Download ----------------
        st.download_button(
            label="⬇️ Download CSV",
            data=df.to_csv(index=False),
            file_name=f"{symbol}_data.csv",
            mime="text/csv"
        )

# ---------------- About Section ----------------
st.markdown("---")
st.markdown(
    """
### ℹ️ About This Dashboard
This project demonstrates **real-time stock market analysis** using Python and Streamlit.
It fetches NSE stock data, applies **technical indicators** like moving averages,
and visualizes trends to support data-driven decision-making.
"""
)
