# 📈 股市周报系统

实时获取美股和A股数据，生成图文并茂的HTML周报。

## 功能特性

- ✅ 实时获取美股主流指数（S&P 500、NASDAQ-100、罗素2000等）
- ✅ 实时获取A股主流指数（上证指数、深证成指、沪深300、中证500）
- ✅ 交互式K线图表（60天历史数据）
- ✅ 价格对比图表（美股 vs A股）
- ✅ 涨跌幅对比分析
- ✅ 美观的HTML周报展示
- ✅ 自动定时生成（支持APScheduler）

## 项目结构

```
stock-weekly-report/
├── main.py                  # 主程序入口
├── data_fetcher.py          # 数据获取模块
├── chart_generator.py       # 图表生成模块
├── report_generator.py      # 报告生成模块
├── requirements.txt         # Python依赖
├── README.md               # 项目说明
└── reports/                # 生成的周报存放
    └── 2026-03-31_weekly_report.html
```

## 依赖安装

```bash
pip install -r requirements.txt
```

## 快速开始

### 1. 生成一次性报告

```bash
python main.py
```

### 2. 生成的文件

报告会保存在 `reports/` 文件夹，文件名格式为 `YYYY-MM-DD_weekly_report.html`

### 3. 查看报告

用浏览器打开生成的HTML文件即可查看完整报告。

## 数据源

- **美股数据**: Yahoo Finance (yfinance)
  - 无需API密钥
  - 实时更新

- **A股数据**: 腾讯财经API
  - 免费使用
  - 实时行情

## 主要指数

### 美股
- SPY: S&P 500（标普500）
- QQQ: NASDAQ-100（纳斯达克100）
- IWM: Russell 2000（罗素2000）

### A股
- 000001.SS: 上证指数
- 399001.SZ: 深证成指
- 000300.SS: 沪深300
- 000905.SS: 中证500

## 扩展功能

### 自动定时生成
修改 `main.py`，添加：

```python
from apscheduler.schedulers.blocking import BlockingScheduler

def schedule_weekly_report():
    scheduler = BlockingScheduler()
    # 每周一早上8点生成报告
    scheduler.add_job(main, 'cron', day_of_week='0', hour=8)
    scheduler.start()

if __name__ == '__main__':
    schedule_weekly_report()
```

## 技术栈

- **Python 3.10+**
- **yfinance**: 美股数据获取
- **pandas**: 数据处理
- **plotly**: 交互式图表
- **requests**: HTTP请求

## 免责声明

本系统仅供学习和参考使用，不构成投资建议。市场有风险，投资需谨慎。

## 许可证

MIT License
