
# 📈 NSE Stock Trend Analyzer

An interactive **Indian Stock Market Dashboard** built using **Python, Streamlit, and Plotly**.  
This application allows users to analyze **NSE-listed stocks** with historical price data and technical indicators like **Moving Averages (MA20 & MA50)**.

---

## 🚀 Features

- 🔍 Analyze **NSE stock symbols** (e.g., TATAMOTORS.NS, RELIANCE.NS)
- ⏳ Multiple **time period selections** (1 month to 2 years)
- 📊 Interactive price trend visualization
- 📉 Technical indicators:
  - 20-Day Moving Average (MA20)
  - 50-Day Moving Average (MA50)
- 📈 Automatic **Bullish / Bearish trend detection**
- 📄 Data preview table
- ⬇️ Download historical data as **CSV**
- ⚡ Clean and responsive UI

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Plotly
- Pandas
- yfinance (or equivalent stock data source)

---

## 📂 Project Structure

```
📁 nse-stock-trend-analyzer/
│
├── app.py          # Streamlit app
├── data.py         # Data processing logic
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/nse-stock-trend-analyzer.git
cd nse-stock-trend-analyzer
```

### 2️⃣ Create Virtual Environment (Optional)
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate    # Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Application
```bash
streamlit run app.py
```

---

## 🧠 How It Works

1. User inputs an NSE stock symbol
2. Historical stock data is fetched
3. Moving averages are calculated
4. Interactive charts are generated
5. Trend insight is displayed

---

## 📊 Use Cases

- Beginner-friendly stock analysis
- Data analytics portfolio project
- Streamlit dashboard demonstration
- Interview project showcase

---

## 📌 Future Enhancements

- RSI & MACD indicators
- Candlestick charts
- Live market updates
- Cloud deployment

---

## 👤 Author

**Mayank Singh**  
Aspiring Data Analyst | Python | Streamlit | Power BI

---

## 📜 Disclaimer

This project is for **educational purposes only** and does not provide financial advice.
