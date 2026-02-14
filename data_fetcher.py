import yfinance as yf
import warnings

warnings.filterwarnings('ignore')

def get_stock_data(ticker_symbol, period="1y"):
    """
    获取股票历史数据
    """
    try:
        stock = yf.Ticker(ticker_symbol)
        hist = stock.history(period=period)
        
        if hist.empty:
            print(f"警告：{ticker_symbol} 没有获取到数据")
            return None
            
        # 获取当前价格（最新收盘价）
        current_price = hist['Close'].iloc[-1]
        
        # 获取股票信息
        info = stock.info
        
        return {
            'hist': hist,
            'current_price': current_price,
            'info': info,
            'ticker': ticker_symbol
        }
    except Exception as e:
        print(f"获取 {ticker_symbol} 数据时出错: {e}")
        return None
