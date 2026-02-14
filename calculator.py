from config import CNY_HKD_RATE, DIVIDEND_DATA

def calculate_holding(stock_code, investment_cny, current_price_hkd=None, current_price_cny=None):
    """
    计算持股数量（考虑汇率）
    """
    if stock_code.startswith('HK'):
        # 港股：人民币转港币投资
        investment_hkd = investment_cny * CNY_HKD_RATE
        if current_price_hkd and current_price_hkd > 0:
            shares = investment_hkd / current_price_hkd
            return {
                'shares': shares,
                'investment_cny': investment_cny,
                'investment_local': investment_hkd,
                'currency': 'HKD',
                'price': current_price_hkd
            }
    else:
        # A股：直接使用人民币
        if current_price_cny and current_price_cny > 0:
            shares = investment_cny / current_price_cny
            return {
                'shares': shares,
                'investment_cny': investment_cny,
                'investment_local': investment_cny,
                'currency': 'CNY',
                'price': current_price_cny
            }
    return None

def calculate_dividend(stock_code, shares, holding_info):
    """
    计算预期分红
    """
    div_data = DIVIDEND_DATA.get(stock_code, {})
    
    if stock_code == 'HK09988':
        annual_div_hkd = div_data.get('annual_dividend_hkd', 0)
        total_div_hkd = shares * annual_div_hkd
        total_div_cny = total_div_hkd / CNY_HKD_RATE
        return {
            'total_dividend_cny': total_div_cny,
            'total_dividend_local': total_div_hkd,
            'currency': 'HKD',
            'note': div_data.get('note', ''),
            'dividend_per_share': annual_div_hkd
        }
    
    elif stock_code == 'SH600900':
        annual_div_cny = div_data.get('annual_dividend_cny', 0)
        total_div_cny = shares * annual_div_cny
        return {
            'total_dividend_cny': total_div_cny,
            'total_dividend_local': total_div_cny,
            'currency': 'CNY',
            'note': div_data.get('note', ''),
            'dividend_per_share': annual_div_cny
        }
    
    elif stock_code == 'HK00800':
        return {
            'total_dividend_cny': 0,
            'total_dividend_local': 0,
            'currency': 'HKD',
            'note': '该公司目前不派发股息',
            'dividend_per_share': 0
        }
    
    return None

def calculate_returns(hist_data, days, current_price):
    """
    计算指定天数的收益率
    """
    if hist_data is None or len(hist_data) < days:
        return None
    
    # 获取N天前的收盘价
    past_price = hist_data['Close'].iloc[-days] if len(hist_data) >= days else hist_data['Close'].iloc[0]
    
    if past_price > 0:
        total_return = (current_price - past_price) / past_price
        return {
            'past_price': past_price,
            'current_price': current_price,
            'total_return': total_return,
            'total_return_pct': total_return * 100
        }
    return None
