#!/usr/bin/env python3
"""
股市周报系统主程序
实时获取美股和A股数据，生成图文并茂的HTML周报
"""

import sys
from data_fetcher import StockDataFetcher
from chart_generator import ChartGenerator
from report_generator import ReportGenerator


def main():
    print("🚀 启动股市周报系统...\n")

    # 1. 获取数据
    print("=" * 50)
    print("第一步：数据获取")
    print("=" * 50)
    fetcher = StockDataFetcher()

    # 获取美股数据
    us_data = fetcher.fetch_us_stocks(period='1y', interval='1d')
    print(f"✅ 成功获取 {len(us_data)} 个美股指数数据")

    # 获取A股数据
    a_data = fetcher.fetch_a_stocks()
    print(f"✅ 成功获取 {len(a_data)} 个A股指数数据\n")

    # 2. 生成图表
    print("=" * 50)
    print("第二步：图表生成")
    print("=" * 50)
    chart_gen = ChartGenerator()

    # 生成对比图表
    comparison_html = chart_gen.generate_price_comparison_chart(us_data, a_data)
    print("✅ 生成价格对比图表")

    # 生成涨跌幅图表
    changes_html = chart_gen.generate_change_chart(us_data, a_data)
    print("✅ 生成涨跌幅图表")

    # 生成K线图
    spy_html = chart_gen.generate_candlestick_chart(us_data, 'SPY', days=60) or ""
    if spy_html:
        print("✅ 生成SPY K线图")
    else:
        print("⚠️  SPY K线图生成失败")

    qqq_html = chart_gen.generate_candlestick_chart(us_data, 'QQQ', days=60) or ""
    if qqq_html:
        print("✅ 生成QQQ K线图")
    else:
        print("⚠️  QQQ K线图生成失败")
    print()

    # 3. 生成报告
    print("=" * 50)
    print("第三步：报告生成")
    print("=" * 50)

    charts = {
        'comparison_html': comparison_html,
        'changes_html': changes_html,
        'spy_html': spy_html,
        'qqq_html': qqq_html
    }

    report_gen = ReportGenerator(us_data, a_data, charts)
    output_file = report_gen.save_report()
    print(f"✅ 报告已生成: {output_file}\n")

    # 4. 总结
    print("=" * 50)
    print("📊 周报摘要")
    print("=" * 50)

    # 美股摘要
    print("\n🇺🇸 美股数据:")
    for ticker, data in list(us_data.items())[:3]:
        raw_close = data['close']
        close = float(raw_close.iloc[0] if hasattr(raw_close, 'iloc') else raw_close)
        raw_change = data.get('change_day', 0)
        change = float(raw_change.iloc[0] if hasattr(raw_change, 'iloc') else raw_change)
        print(f"  • {data['name']} ({ticker}): ${close:.2f} ({change:+.2f}%)")

    # A股摘要
    print("\n🇨🇳 A股数据:")
    for code, data in list(a_data.items())[:3]:
        close = float(data['close'])
        change = float(data.get('change', 0))
        print(f"  • {data['name']} ({code}): {close:.2f} ({change:+.2f}%)")

    print("\n✨ 周报生成完成！")
    print(f"📂 文件位置: {output_file}")
    print(f"💻 请用浏览器打开此文件查看完整报告")
    return output_file


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n❌ 出错了: {e}")
        sys.exit(1)
