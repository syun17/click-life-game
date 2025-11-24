import pandas as pd
import datacreate
NIKKEI_DOW_DF = datacreate.create_data()
tmp_data = {
        "time": {
            "year": 0,
            "month": 0
        },
        "assets": {
            "total": 0,
            "saving": 0,
            "investment": 0,
            "debt": 0
        },
        "income": {
            "total": 0,
            "salary": 0,
            "income": 0,
            "bonus": 0
        },
        "expenditure": {
            "total": 0,
            "tax": 0,
            "rentHome": 0,
            "utilityExpenses": 0,
            "foodExpenses": 0,
            "repayment": 0
        },
        "status": {
            "hp": 0,
            "int": 0,
            "skill": 0
        },
        "nikkei_dow":{
            "value": 0,
            "change_percent": 0
        },
        "investment_status": {
            "accumulate_amount": 0
        }
    }
def click(data):
    # Received data: {'time': {'year': 1970, 'month': 4}, 'assets': {'total': -5760000, 'saving': 0, 'investment': 0, 'debt': 5760000}, 'income': {'total': 250000, 'salary': 250000, 'income': 0}, 'expenditure': {'total': 190000, 'tax': 80000, 'rentHome': 50000, 'utilityExpenses': 30000, 'foodExpenses': 30000, 'repayment': 30000}, 'status': {'hp': 50, 'int': 50, 'skill': 50}}

    for key in data:
        for name in data[key]:
            tmp_data[key][name] = data[key][name]
    
    amount = tmp_data['investment_status']['accumulate_amount']

    if tmp_data['assets']['saving'] < amount:
        amount = tmp_data['assets']['saving']
    tmp_data['assets']['saving'] -= amount
    tmp_data['assets']['investment'] += amount
    tmp_data['assets']['investment_amount'] += amount
    
    tmp_data["time"]["month"] += 1
    if tmp_data["time"]["month"] > 12:
        tmp_data["time"]["month"] = 1
        tmp_data["time"]["year"] += 1
    
    year = tmp_data["time"]["year"]
    month = tmp_data["time"]["month"]
    nikkei_dow = process_data(year, month)
    tmp_data["nikkei_dow"]["value"] = nikkei_dow[2]
    tmp_data["nikkei_dow"]["change_percent"] = nikkei_dow[3]

    # 月初めの処理
    # ボーナス・昇給の反映
    if(month == 4):
        tmp_data['income']['salary'] = int(int(tmp_data['income']['salary']) * 1.03)
        tmp_data['income']['bonus'] = tmp_data['income']['salary'] * 2
        tmp_data['assets']['debt'] = int(int(tmp_data['assets']['debt']) * 1.03)
        tmp_data['expenditure']['repayment'] = int(int(tmp_data['expenditure']['repayment']) * 1.03)
    
    

    # 収入・支出の計算
    tmp_data['income']['total'] = int(tmp_data['income']['salary']) + int(tmp_data['income']['income'])
    tmp_data['expenditure']['rentHome'] = int(int(tmp_data['income']['salary']) * 0.3)

    if month == 6 or month == 12:
        tmp_data['income']['total'] += int(tmp_data['income']['bonus'])

    tmp_data['expenditure']['tax'] = int(int(tmp_data['income']['total']) * 0.3)
    # 返済額は借金を超えないように調整
    tmp_data['expenditure']['repayment'] = min(int(tmp_data['expenditure']['repayment']), int(tmp_data['assets']['debt']))
    
    tmp_data['expenditure']['total'] = int(tmp_data['expenditure']['tax']) + int(tmp_data['expenditure']['rentHome']) + int(tmp_data['expenditure']['utilityExpenses']) + int(tmp_data['expenditure']['foodExpenses']) + int(tmp_data['expenditure']['repayment'])

    tmp_data['assets']['saving'] += int(tmp_data['income']['total']) - int(tmp_data['expenditure']['total'])
    tmp_data['assets']['debt'] -= int(tmp_data['expenditure']['repayment'])
    tmp_data['assets']['investment'] = int((tmp_data['assets']['investment']) * (1 + tmp_data["nikkei_dow"]["change_percent"]/100))
    if tmp_data['assets']['investment_amount'] != 0:
        tmp_data['assets']['unrealized_gain_loss'] = int((int(tmp_data['assets']['investment']) / int(tmp_data['assets']['investment_amount'])-1) * 10000)/100
    tmp_data['assets']['total'] = tmp_data['assets']['saving'] + int(tmp_data['assets']['investment']) - int(tmp_data['assets']['debt'])

    

    
    
    
    return tmp_data

def buy(data, qty):
    for key in data:
        for name in data[key]:
            tmp_data[key][name] = data[key][name]
    while(tmp_data['assets']['saving'] <= int(tmp_data['nikkei_dow']['value']) * qty and qty > 0):
        qty -= 1
    tmp_data['assets']['saving'] -= int(tmp_data['nikkei_dow']['value']) * qty
    tmp_data['assets']['investment'] += int(tmp_data['nikkei_dow']['value']) * qty
    tmp_data['assets']['investment_amount'] += int(tmp_data['nikkei_dow']['value']) * qty
    if tmp_data['assets']['investment_amount'] != 0:
        tmp_data['assets']['unrealized_gain_loss'] = int((int(tmp_data['assets']['investment']) / int(tmp_data['assets']['investment_amount'])-1) * 10000)/100
    return tmp_data

def sell(data, qty):
    for key in data:
        for name in data[key]:
            tmp_data[key][name] = data[key][name]
    while(tmp_data['assets']['investment'] <= int(tmp_data['nikkei_dow']['value']) * qty and qty > 0):
        qty -= 1
    tmp_data['assets']['saving'] += int(tmp_data['nikkei_dow']['value']) * qty
    tmp_data['assets']['investment'] -= int(tmp_data['nikkei_dow']['value']) * qty
    tmp_data['assets']['investment_amount'] -= int(tmp_data['nikkei_dow']['value'] / (1 + tmp_data['assets']['unrealized_gain_loss']/100)) * qty
    if tmp_data['assets']['investment_amount'] != 0:
        tmp_data['assets']['unrealized_gain_loss'] = int((int(tmp_data['assets']['investment']) / int(tmp_data['assets']['investment_amount'])-1) * 10000)/100
    else:
        tmp_data['assets']['unrealized_gain_loss'] = 0
    return tmp_data



def process_data(year: int, month: int) -> str:
    filtered_df = NIKKEI_DOW_DF[(NIKKEI_DOW_DF['年'] == year) & (NIKKEI_DOW_DF['月'] == month)]
    if filtered_df.empty:
        return f"No data available for {year}-{month:02d}."
    return filtered_df.values[0].tolist()