import plotly.graph_objects as go
import plotly.subplots as subplots
from plotly.subplots import make_subplots
import pandas as pd


class ChartGenerator:
    """生成交互式图表"""

    @staticmethod
    def generate_candlestick_chart(stock_data, ticker_name, days=60):
        """生成K线图"""
        if ticker_name not in stock_data or stock_data[ticker_name].get('data') is None:
            return None

        try:
            data = stock_data[ticker_name]['data'].tail(days)
            if data.empty:
                return None

            name = stock_data[ticker_name]['name']

            fig = go.Figure(data=[go.Candlestick(
                x=data.index,
                open=data['Open'],
                high=data['High'],
                low=data['Low'],
                close=data['Close'],
                name=name
            )])

            fig.update_layout(
                title=f"{name} ({ticker_name}) - K线图",
                yaxis_title="价格 ($)",
                xaxis_title="日期",
                template="plotly_white",
                height=500,
                hovermode='x unified'
            )

            return fig.to_html(div_id=f"chart_{ticker_name}", include_plotlyjs=False)
        except Exception as e:
            print(f"❌ 生成 {ticker_name} K线图失败: {e}")
            return None

    @staticmethod
    def generate_price_comparison_chart(us_data, a_data):
        """生成价格对比图表"""
        # 准备美股数据
        us_tickers = list(us_data.keys())[:3]
        us_closes = [us_data[t]['close'] for t in us_tickers]
        us_names = [us_data[t]['name'] for t in us_tickers]

        # 准备A股数据
        a_codes = list(a_data.keys())[:3]
        a_closes = [a_data[c]['close'] for c in a_codes]
        a_names = [a_data[c]['name'] for c in a_codes]

        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=("美股主流指数", "A股主流指数"),
            specs=[[{"type": "bar"}, {"type": "bar"}]]
        )

        # 美股柱子
        if us_closes:
            fig.add_trace(
                go.Bar(x=us_names, y=us_closes, name="美股", marker_color='#1f77b4'),
                row=1, col=1
            )

        # A股柱子
        if a_closes:
            fig.add_trace(
                go.Bar(x=a_names, y=a_closes, name="A股", marker_color='#ff7f0e'),
                row=1, col=2
            )

        fig.update_xaxes(title_text="指数", row=1, col=1)
        fig.update_xaxes(title_text="指数", row=1, col=2)
        fig.update_yaxes(title_text="收盘价", row=1, col=1)
        fig.update_yaxes(title_text="收盘价", row=1, col=2)

        fig.update_layout(
            title_text="美股 vs A股 - 主流指数收盘价对比",
            height=400,
            showlegend=False,
            template="plotly_white"
        )

        return fig.to_html(div_id="chart_comparison", include_plotlyjs=False)

    @staticmethod
    def generate_change_chart(us_data, a_data):
        """生成涨跌幅图表"""
        # 美股涨跌幅
        us_tickers = list(us_data.keys())[:4]
        us_changes = []
        us_names = []

        for t in us_tickers:
            if 'change_day' in us_data[t]:
                raw = us_data[t]['change_day']
                change_val = float(raw.iloc[0] if hasattr(raw, 'iloc') else raw)
                us_changes.append(change_val)
                us_names.append(us_data[t]['name'])

        # A股涨跌幅
        a_codes = list(a_data.keys())[:4]
        a_changes = []
        a_names = []

        for c in a_codes:
            if 'change' in a_data[c]:
                change_val = float(a_data[c]['change'])
                a_changes.append(change_val)
                a_names.append(a_data[c]['name'])

        # 合并数据
        all_names = us_names + a_names
        all_changes = us_changes + a_changes

        if len(all_changes) == 0:
            # 返回空图表
            fig = go.Figure()
            fig.update_layout(title="无可用数据")
            return fig.to_html(div_id="chart_changes", include_plotlyjs=False)

        colors = []
        for x in all_changes:
            x_val = float(x)
            colors.append('#28a745' if x_val > 0 else '#dc3545')

        fig = go.Figure(data=[
            go.Bar(
                y=all_names,
                x=all_changes,
                orientation='h',
                marker=dict(color=colors),
                text=[f"{float(x):.2f}%" for x in all_changes],
                textposition='outside'
            )
        ])

        fig.update_layout(
            title="美股 + A股 - 日均涨跌幅对比",
            xaxis_title="涨跌幅 (%)",
            yaxis_title="指数",
            height=400,
            template="plotly_white",
            hovermode='closest'
        )

        return fig.to_html(div_id="chart_changes", include_plotlyjs=False)
