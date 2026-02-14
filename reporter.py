from datetime import datetime
from config import CNY_HKD_RATE, STOCK_NAMES, TIME_RANGES

def print_header():
    print("=" * 70)
    print("股票投资分析报告")
    print("=" * 70)
    print(f"分析日期: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"汇率: 1人民币 = {CNY_HKD_RATE} 港币")
    print("-" * 70)

def print_holdings(results):
    print("\n【持股计算】")
    print("-" * 70)
    print(f"{'股票代码':<12} {'投资额(CNY)':<12} {'股价':<10} {'持股数量':<16} {'市值(CNY)':<14}")
    print("-" * 70)
    
    total_investment = 0
    total_market_value_cny = 0
    
    for code, result in results.items():
        holding = result['holding']
        shares = holding['shares']
        price = holding['price']
        investment_cny = holding['investment_cny']
        
        # 计算当前市值（人民币）
        if code.startswith('HK'):
            market_value_cny = (shares * price) / CNY_HKD_RATE
        else:
            market_value_cny = shares * price
        
        total_investment += investment_cny
        total_market_value_cny += market_value_cny
        
        stock_name = STOCK_NAMES.get(code, code)
        price_unit = 'HKD' if code.startswith('HK') else 'CNY'
        
        print(f"{code} ({stock_name}):")
        print(f"  {investment_cny:<12,.0f} {price:<10.3f}{price_unit} {shares:<16.2f} {market_value_cny:<14,.2f}")
    
    print("-" * 70)
    print(f"{'合计':<12} {total_investment:<12,.0f} {'':<10} {'':<16} {total_market_value_cny:<14,.2f}")
    
    profit_loss = total_market_value_cny - total_investment
    profit_loss_pct = (total_market_value_cny / total_investment - 1) * 100
    print(f"持仓盈亏: {profit_loss:,.2f} CNY ({profit_loss_pct:.2f}%)")
    
    return total_investment, total_market_value_cny

def print_dividends(results, total_investment):
    print("\n【预期分红】")
    print("-" * 70)
    print(f"{'股票代码':<12} {'持股数量':<12} {'每股股息':<12} {'总股息(CNY)':<16} {'备注'}")
    print("-" * 70)
    
    total_dividend_cny = 0
    
    for code, result in results.items():
        holding = result['holding']
        dividend = result['dividend']
        shares = holding['shares']
        
        div_per_share = dividend.get('dividend_per_share', 0)
        div_per_share_unit = dividend.get('currency', '')
        total_div_cny = dividend.get('total_dividend_cny', 0)
        note = dividend.get('note', '')
        
        total_dividend_cny += total_div_cny
        
        stock_name = STOCK_NAMES.get(code, code)
        
        print(f"{code} ({stock_name}):")
        if div_per_share > 0:
            print(f"  {shares:<12.2f} {div_per_share:.3f}{div_per_share_unit:<8} {total_div_cny:<16.2f} {note}")
        else:
            print(f"  {shares:<12.2f} {'无股息':<12} {0:<16.2f} {note}")
    
    print("-" * 70)
    print(f"{'合计':<12} {'':<12} {'':<12} {total_dividend_cny:<16,.2f}")
    
    div_yield = (total_dividend_cny / total_investment) * 100 if total_investment > 0 else 0
    print(f"预期分红率: {div_yield:.2f}%")
    
    return total_dividend_cny

def print_returns(results):
    print("\n【区间涨跌幅】")
    print("-" * 80)
    print(f"{'股票代码':<12} {'项目':<12} {'过去1年':<16} {'过去6个月':<16} {'过去3个月'}")
    print("-" * 80)
    
    for code, result in results.items():
        returns = result['returns']
        stock_name = STOCK_NAMES.get(code, code)
        
        print(f"{code} ({stock_name}):")
        
        # 价格行
        price_line = f"{'价格':<12}"
        for range_name in TIME_RANGES.keys():
            if range_name in returns:
                price_line += f" {returns[range_name]['past_price']:<15.3f}"
            else:
                price_line += f" {'N/A':<15}"
        print(price_line)
        
        # 涨跌行
        return_line = f"{'涨跌幅':<12}"
        for range_name in TIME_RANGES.keys():
            if range_name in returns:
                ret_pct = returns[range_name]['total_return_pct']
                arrow = "↑" if ret_pct > 0 else "↓"
                return_line += f" {ret_pct:>5.2f}%{arrow:<9}"
            else:
                return_line += f" {'N/A':<15}"
        print(return_line)
        print()
    
    print("-" * 80)

def print_summary(total_investment, total_market_value_cny, total_dividend_cny):
    print("\n【投资摘要】")
    print("-" * 50)
    
    profit_loss = total_market_value_cny - total_investment
    profit_loss_pct = (total_market_value_cny / total_investment - 1) * 100 if total_investment > 0 else 0
    div_yield = (total_dividend_cny / total_investment) * 100 if total_investment > 0 else 0
    
    print(f"总投资额: {total_investment:,.2f} CNY")
    print(f"当前市值: {total_market_value_cny:,.2f} CNY")
    print(f"持仓盈亏: {profit_loss:,.2f} CNY")
    print(f"盈亏比例: {profit_loss_pct:.2f}%")
    print(f"预期年化分红: {total_dividend_cny:,.2f} CNY")
    print(f"预期分红率: {div_yield:.2f}%")
    print("=" * 50)
    print("注：")
    print("1. 股价数据来自yfinance，分红数据基于搜索结果手动录入")
    print("2. 文远知行(HK00800)目前无股息支付")
    print("3. 长江电力分红基于2025年中期数据，不代表全年")
    print("4. 汇率请根据实际情况更新")
