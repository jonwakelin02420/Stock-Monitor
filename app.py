import streamlit as st
import pandas as pd
import yfinance as yf

# 1. Setup your "Buy Zone" Targets
# Based on the $4M portfolio strategy and "Fair Value" research
watchlist = {
    'VRT': {'name': 'Vertiv', 'target_price': 300.0, 'target_pe': 35.0},
    'GEV': {'name': 'GE Vernova', 'target_price': 800.0, 'target_pe': 30.0},
    'MU': {'name': 'Micron', 'target_price': 110.0, 'target_pe': 15.0}
}

st.set_page_config(page_title="High-Conviction Monitor", layout="wide")
st.title("🚀 High-Conviction Portfolio Monitor")
st.write("Monitoring 'Buy Zones' using Live Yahoo Finance Data")

# 2. Function to fetch data from Yahoo Statistics
def get_yahoo_data(ticker):
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        # Pulling exact current price and Forward P/E (as seen on Statistics tab)
        current_price = info.get('currentPrice')
        forward_pe = info.get('forwardPE')
        
        return current_price, forward_pe
    except Exception as e:
        return None, None

# 3. Process the Watchlist
rows = []
for ticker, targets in watchlist.items():
    price, pe = get_yahoo_data(ticker)
    
    # Determine if it's in the "Buy Zone" (5% of target price or target P/E)
    is_buy_price = price <= (targets['target_price'] * 1.05) if price else False
    is_buy_pe = pe <= targets['target_pe'] if pe else False
    
    rows.append({
        'Ticker': ticker,
        'Name': targets['name'],
        'Current Price': f"${price:,.2f}" if price else "N/A",
        'Forward P/E': round(pe, 2) if pe else "N/A",
        'Target Price': f"${targets['target_price']}",
        'Target P/E': targets['target_pe'],
        'Status': "✅ BUY ZONE" if (is_buy_price or is_buy_pe) else "⏳ Waiting"
    })

# 4. Display the Table
df = pd.DataFrame(rows)

def highlight_rows(row):
    if "BUY ZONE" in row['Status']:
        return ['background-color: #90ee90'] * len(row)
    return [''] * len(row)

st.header("Strategic Watchlist")
st.table(df.style.apply(highlight_rows, axis=1))

# 5. Implementation Guardrails
st.info("⚠️ **The 5% Rule:** Ensure any new position does not exceed $200,000 (5% of $4M).")