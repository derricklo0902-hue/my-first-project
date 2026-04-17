import yfinance as yf
import mplfinance as mpf
import pandas as pd

def search_stock_advanced():
    # 1. 輸入股票代號
    stock_id = input("請輸入股票代碼 (如 2330.TW 或 NVDA): ").upper()
    
    # 2. 選擇時間區間
    print("\n請選擇想查看的區間：")
    print("1. 六天 (6d)")
    print("2. 六周 (6wk)")
    print("3. 六個月 (6mo)")
    choice = input("請輸入選項 (1/2/3): ")
    
    # 對應 yfinance 的 period 參數
    period_map = {"1": "6d", "2": "6wk", "3": "6mo"}
    selected_period = period_map.get(choice, "6mo") # 預設六個月
    
    # 3. 抓取資料
    print(f"\n正在抓取 {stock_id} 的 {selected_period} 資料...")
    stock = yf.Ticker(stock_id)
    df = stock.history(period=selected_period)
    
    if df.empty:
        print("❌ 找不到資料，請確認代碼與連線。")
        return

    # 4. 顯示基本行情
    latest_price = df['Close'].iloc[-1]
    change = latest_price - df['Close'].iloc[0]
    print("-" * 30)
    print(f"最新價格: {latest_price:.2f}")
    print(f"區間漲跌: {change:+.2f}")
    print("-" * 30)

    # 5. 繪製專業 K 線圖
    # type='candle' 是 K 線, volume=True 會顯示成交量
    mpf.plot(df, 
             type='candle', 
             style='charles', 
             title=f"{stock_id} - {selected_period} Trend",
             ylabel='Price',
             volume=True, 
             ylabel_lower='Volume')

if __name__ == "__main__":
    search_stock_advanced()
    