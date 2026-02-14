# 配置参数

# 股票代码映射（yfinance格式）
STOCKS = {
    'HK09988': '9988.HK',      # 阿里巴巴-SW
    'HK00800': '0800.HK',       # 文远知行
    'SH600900': '600900.SS'     # 长江电力
}

# 投资金额（人民币）
INVESTMENT = {
    'HK09988': 200000,  # 20万人民币
    'HK00800': 100000,  # 10万人民币
    'SH600900': 200000   # 20万人民币
}

# 汇率配置（人民币兑港币）
CNY_HKD_RATE = 1.07  # 1人民币 ≈ 1.07港币

# 时间区间配置
TIME_RANGES = {
    '1年': 365,
    '6个月': 180,
    '3个月': 90
}

# 分红数据
DIVIDEND_DATA = {
    'HK09988': {
        'annual_dividend_hkd': 1.96,
        'currency': 'HKD',
        'note': '基于年化股息收益率1.36%估算'
    },
    'HK00800': {
        'annual_dividend_hkd': 0,
        'currency': 'HKD',
        'note': '该公司目前不派发股息'
    },
    'SH600900': {
        'annual_dividend_cny': 0.21,
        'currency': 'CNY',
        'note': '基于2025年中期分红数据'
    }
}

# 股票名称映射
STOCK_NAMES = {
    'HK09988': '阿里巴巴',
    'HK00800': '文远知行',
    'SH600900': '长江电力'
}
