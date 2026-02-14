from config import STOCKS, INVESTMENT, TIME_RANGES
from data_fetcher import get_stock_data
from calculator import calculate_holding, calculate_dividend, calculate_returns
from reporter import (
    print_header, 
    print_holdings, 
    print_dividends, 
    print_returns, 
    print_summary
)

def main():
    # 打印头部信息
    print_header()
    
    # 存储所有结果
    results = {}
    stock_data = {}
    
    # 第一步：获取所有股票数据
    for code, ticker in STOCKS.items():
        print(f"正在获取 {code} ({ticker}) 数据...")
        data = get_stock_data(ticker, period="1y")
        if data:
            stock_data[code] = data
            unit = 'HKD' if code.startswith('HK') else 'CNY'
            print(f"  ✓ 当前价格: {data['current_price']:.3f} {unit}")
        else:
            print(f"  ✗ 获取失败")
    
    print("-" * 70)
    
    # 第二步：计算持股、分红和收益
    for code in STOCKS.keys():
        if code not in stock_data:
            continue
            
        data = stock_data[code]
        current_price = data['current_price']
        
        # 计算持股
        if code.startswith('HK'):
            holding = calculate_holding(code, INVESTMENT[code], current_price_hkd=current_price)
        else:
            holding = calculate_holding(code, INVESTMENT[code], current_price_cny=current_price)
        
        if holding:
            # 计算分红
            dividend = calculate_dividend(code, holding['shares'], holding)
            
            # 计算各区间收益
            returns = {}
            for range_name, days in TIME_RANGES.items():
                ret_data = calculate_returns(data['hist'], days, current_price)
                if ret_data:
                    returns[range_name] = ret_data
            
            results[code] = {
                'holding': holding,
                'dividend': dividend,
                'returns': returns,
                'current_price': current_price
            }
    
    # 第三步：输出报告
    if not results:
        print("未获取到有效结果。")
        return

    # 1. 持股计算
    total_investment, total_market_value_cny = print_holdings(results)
    
    # 2. 预期分红
    total_dividend_cny = print_dividends(results, total_investment)
    
    # 3. 区间涨跌幅
    print_returns(results)
    
    # 4. 投资摘要
    print_summary(total_investment, total_market_value_cny, total_dividend_cny)

if __name__ == "__main__":
    main()
