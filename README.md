# 股票投资分析工具 (Stock Selector)

这是一个简单的股票投资分析脚本，用于获取指定股票（港股和A股）的实时数据，并根据预设的投资金额计算持股数量、预期分红以及不同时间区间的涨跌幅。

## 功能特点

- **多市场支持**：支持港股（HK）和 A 股（SH/SZ）的数据获取。
- **投资模拟**：根据预设的人民币投资额，自动计算可买入的股票数量（港股会自动进行汇率换算）。
- **收益分析**：计算过去 1 年、6 个月和 3 个月的区间涨跌幅。
- **分红估算**：根据手动录入的分红数据，估算年度预期收益。
- **模块化设计**：代码结构清晰，易于扩展和维护。

## 项目结构

```text
.
├── main.py          # 程序入口，负责整体流程控制
├── config.py        # 配置文件，包含股票列表、投资金额、汇率等
├── data_fetcher.py  # 数据获取模块，封装 yfinance API 调用
├── calculator.py    # 计算逻辑模块，处理持股、分红和收益率计算
├── reporter.py      # 报告输出模块，负责格式化打印分析结果
└── requirements.txt # 项目依赖项
```

## 安装与运行

### 1. 安装依赖

本项目依赖 `yfinance`, `pandas` 和 `numpy`。你可以使用 pip 安装：

```bash
pip install yfinance pandas numpy
```

或者使用虚拟环境（推荐）：

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install yfinance pandas numpy
```

### 2. 配置参数

在 [config.py](config.py) 中修改以下内容：
- `STOCKS`: 股票代码映射（yfinance 格式）。
- `INVESTMENT`: 计划投资的人民币金额。
- `CNY_HKD_RATE`: 实时汇率。
- `DIVIDEND_DATA`: 股票的分红信息。

### 3. 运行分析

```bash
python3 main.py
```

## 注意事项

1. **数据来源**：股价数据通过 `yfinance` 库从 Yahoo Finance 获取，可能存在延迟。
2. **汇率**：汇率默认为静态配置，建议在运行前根据实际情况更新 [config.py](config.py)。
3. **API 限制**：频繁请求可能导致 `yfinance` 触发 "Too Many Requests" 限制，请避免短时间内大量运行。
4. **分红数据**：分红数据为手动维护，建议定期核对最新财报数据。

## 免责声明

本工具仅供学习和参考使用，不构成任何投资建议。股市有风险，入市需谨慎。
