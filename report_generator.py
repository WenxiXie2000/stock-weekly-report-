from datetime import datetime
import os


class ReportGenerator:
    """生成HTML周报"""

    def __init__(self, us_data, a_data, charts):
        self.us_data = us_data
        self.a_data = a_data
        self.charts = charts
        self.report_time = datetime.now()

    def generate_us_table(self):
        """生成美股数据表"""
        rows = ""
        for ticker, data in list(self.us_data.items())[:3]:
            raw_change = data.get('change_day', 0)
            change_day = float(raw_change.iloc[0] if hasattr(raw_change, 'iloc') else raw_change)
            raw_close = data['close']
            close_val = float(raw_close.iloc[0] if hasattr(raw_close, 'iloc') else raw_close)
            change_color = 'green' if change_day > 0 else 'red'
            rows += f"""
            <tr>
                <td>{data['name']}</td>
                <td>{ticker}</td>
                <td>${close_val:.2f}</td>
                <td style="color: {change_color};">{change_day:+.2f}%</td>
            </tr>
            """
        return rows

    def generate_a_table(self):
        """生成A股数据表"""
        rows = ""
        for code, data in list(self.a_data.items())[:3]:
            change = float(data.get('change', 0))
            change_color = 'green' if change > 0 else 'red'
            rows += f"""
            <tr>
                <td>{data['name']}</td>
                <td>{code}</td>
                <td>{float(data['close']):.2f}</td>
                <td style="color: {change_color};">{change:+.2f}%</td>
            </tr>
            """
        return rows

    def generate_html(self):
        """生成完整HTML报告"""
        us_table = self.generate_us_table()
        a_table = self.generate_a_table()

        html = f"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>股市周报 - {self.report_time.strftime('%Y年%m月%d日')}</title>
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            color: #333;
        }}

        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 12px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            overflow: hidden;
        }}

        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}

        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
            font-weight: 700;
        }}

        .header p {{
            font-size: 1.1em;
            opacity: 0.9;
        }}

        .content {{
            padding: 40px;
        }}

        .section {{
            margin-bottom: 50px;
        }}

        .section h2 {{
            font-size: 1.8em;
            color: #667eea;
            margin-bottom: 20px;
            border-left: 4px solid #667eea;
            padding-left: 15px;
        }}

        .data-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 30px;
            margin-bottom: 30px;
        }}

        .data-card {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            border: 1px solid #e9ecef;
        }}

        .data-card h3 {{
            color: #495057;
            margin-bottom: 15px;
            font-size: 1.1em;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
        }}

        th {{
            background: #667eea;
            color: white;
            padding: 12px;
            text-align: left;
            font-weight: 600;
        }}

        td {{
            padding: 10px 12px;
            border-bottom: 1px solid #dee2e6;
        }}

        tr:hover {{
            background: #f8f9fa;
        }}

        .chart-section {{
            margin: 30px 0;
        }}

        .chart-container {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 20px;
            border: 1px solid #e9ecef;
        }}

        .footer {{
            background: #f8f9fa;
            padding: 30px 40px;
            text-align: center;
            color: #6c757d;
            border-top: 1px solid #dee2e6;
        }}

        .footer p {{
            margin: 5px 0;
            font-size: 0.95em;
        }}

        .timestamp {{
            color: #999;
            font-size: 0.9em;
        }}

        .green {{
            color: #28a745;
        }}

        .red {{
            color: #dc3545;
        }}

        @media (max-width: 768px) {{
            .data-grid {{
                grid-template-columns: 1fr;
            }}

            .header h1 {{
                font-size: 1.8em;
            }}

            .content {{
                padding: 20px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <!-- 页头 -->
        <div class="header">
            <h1>📈 股市周报</h1>
            <p>{self.report_time.strftime('%Y年%m月%d日 %A')}</p>
            <p class="timestamp">数据更新时间: {self.report_time.strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>

        <!-- 主要内容 -->
        <div class="content">

            <!-- 美股部分 -->
            <div class="section">
                <h2>🇺🇸 美股主流指数</h2>
                <div class="data-grid">
                    <div class="data-card">
                        <h3>收盘价</h3>
                        <table>
                            <thead>
                                <tr>
                                    <th>指数</th>
                                    <th>代码</th>
                                    <th>价格</th>
                                    <th>日涨幅</th>
                                </tr>
                            </thead>
                            <tbody>
                                {us_table}
                            </tbody>
                        </table>
                    </div>
                    <div class="chart-container" id="chart_comparison" style="min-height: 400px;"></div>
                </div>
            </div>

            <!-- A股部分 -->
            <div class="section">
                <h2>🇨🇳 A股主流指数</h2>
                <div class="data-grid">
                    <div class="data-card">
                        <h3>收盘价</h3>
                        <table>
                            <thead>
                                <tr>
                                    <th>指数</th>
                                    <th>代码</th>
                                    <th>价格</th>
                                    <th>日涨幅</th>
                                </tr>
                            </thead>
                            <tbody>
                                {a_table}
                            </tbody>
                        </table>
                    </div>
                    <div class="chart-container" id="chart_changes" style="min-height: 400px;"></div>
                </div>
            </div>

            <!-- 图表部分 -->
            <div class="section chart-section">
                <h2>📊 数据可视化</h2>
                <div class="chart-container" id="chart_spy" style="min-height: 500px;"></div>
                <div class="chart-container" id="chart_qqq" style="min-height: 500px;"></div>
            </div>

        </div>

        <!-- 页脚 -->
        <div class="footer">
            <p><strong>免责声明：</strong>本报告仅供参考，不构成投资建议。市场有风险，投资需谨慎。</p>
            <p>数据来源：Yahoo Finance、腾讯财经</p>
            <p>© 2026 Stock Weekly Report System</p>
        </div>

    </div>

    <script>
        {self.charts.get('comparison_html', '')}
        {self.charts.get('changes_html', '')}
        {self.charts.get('spy_html', '')}
        {self.charts.get('qqq_html', '')}
    </script>
</body>
</html>
        """
        return html

    def save_report(self, output_dir="reports"):
        """保存报告到文件"""
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        filename = f"{self.report_time.strftime('%Y-%m-%d')}_weekly_report.html"
        filepath = os.path.join(output_dir, filename)

        html = self.generate_html()
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html)

        return filepath
