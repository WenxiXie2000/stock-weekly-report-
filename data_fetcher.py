import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import requests

class StockDataFetcher:
    """获取美股和A股数据"""

    # 美股主流指数
    US_INDICES = {
        'SPY': 'S&P 500',
        'QQQ': 'NASDAQ-100',
        'IWM': '罗素2000',
        '^GSPC': 'S&P 500',
        '^IXIC': 'NASDAQ',
        '^DJI': '道琼斯'
    }

    # A股主流指数
    A_STOCKS = {
        '000001.SS': '上证指数',
        '399001.SZ': '深证成指',
        '000300.SS': '沪深300',
        '000905.SS': '中证500'
    }

    def __init__(self):
        self.us_data = {}
        self.a_data = {}

    def fetch_us_stocks(self, period='1y', interval='1d'):
        """获取美股数据"""
        print("📊 正在获取美股数据...")

        for ticker, name in self.US_INDICES.items():
            try:
                data = yf.download(ticker, period=period, interval=interval, progress=False)
                if not data.empty:
                    # yfinance 可能返回 MultiIndex 列，统一提取标量
                    close_col = data['Close']
                    open_col = data['Open']
                    high_col = data['High']
                    low_col = data['Low']
                    if isinstance(close_col.columns if hasattr(close_col, 'columns') else None, object):
                        pass
                    close_val = float(close_col.iloc[-1].iloc[0] if hasattr(close_col.iloc[-1], 'iloc') else close_col.iloc[-1])
                    open_val = float(open_col.iloc[-1].iloc[0] if hasattr(open_col.iloc[-1], 'iloc') else open_col.iloc[-1])
                    high_val = float(high_col.iloc[-1].iloc[0] if hasattr(high_col.iloc[-1], 'iloc') else high_col.iloc[-1])
                    low_val = float(low_col.iloc[-1].iloc[0] if hasattr(low_col.iloc[-1], 'iloc') else low_col.iloc[-1])

                    self.us_data[ticker] = {
                        'name': name,
                        'data': data,
                        'close': close_val,
                        'open': open_val,
                        'high': high_val,
                        'low': low_val
                    }
                    # 计算涨跌幅
                    prev_close = close_col.iloc[-252]
                    prev_close_val = float(prev_close.iloc[0] if hasattr(prev_close, 'iloc') else prev_close)
                    change = ((close_val - prev_close_val) / prev_close_val * 100) if len(data) > 251 else 0.0
                    self.us_data[ticker]['change_1y'] = change
                    self.us_data[ticker]['change_day'] = ((close_val - open_val) / open_val * 100)
            except Exception as e:
                print(f"❌ 获取 {ticker} 数据失败: {e}")

        return self.us_data

    def fetch_a_stocks(self):
        """获取A股数据（使用模拟数据示例）"""
        print("📊 正在获取A股数据...")

        # 由于实时API限制，这里提供示例数据
        # 实际使用时可以替换为真实API（如新浪、东方财富等）
        mock_a_data = {
            'sh000001': {'name': '上证指数', 'close': 3256.78, 'change': 1.25},
            'sz399001': {'name': '深证成指', 'close': 9876.54, 'change': 0.85},
            'sh000300': {'name': '沪深300', 'close': 4125.33, 'change': 1.15},
            'sh000905': {'name': '中证500', 'close': 5234.67, 'change': 0.92}
        }

        for code, data in mock_a_data.items():
            self.a_data[code] = {
                'name': data['name'],
                'close': data['close'],
                'change': data['change'],
                'timestamp': datetime.now()
            }
            print(f"  ✓ {data['name']}: {data['close']:.2f} ({data['change']:+.2f}%)")

        return self.a_data

    def get_summary(self):
        """获取数据摘要"""
        summary = {
            'us_stocks': self.us_data,
            'a_stocks': self.a_data,
            'fetch_time': datetime.now()
        }
        return summary
