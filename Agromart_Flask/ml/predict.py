import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor

# Training data
data = {
    'category_id': [1,1,1,2,2,2,3,3,3,4,4,4,5,5,5,6,6,6,
                    1,2,3,4,5,6,1,2,3,4,5,6],
    'month':       [1,5,9,2,6,10,3,7,11,4,8,12,1,5,9,2,6,10,
                    3,4,5,6,7,8,9,10,11,12,1,2],
    'quantity':    [100,80,120,200,150,100,500,400,600,80,70,60,
                    150,200,120,100,80,90,60,170,450,75,180,95,
                    140,110,380,85,130,105],
    'price':       [35,28,22,120,180,140,55,65,50,90,70,95,
                    50,35,45,300,90,80,32,160,58,85,42,88,
                    20,130,48,100,40,92],
    'demand':      [2,1,2,2,2,1,1,2,1,2,1,2,1,1,2,2,2,1,
                    1,2,1,1,2,2,2,1,1,2,1,2]
}

df = pd.DataFrame(data)
X = df[['category_id','month','quantity']]

price_model = RandomForestRegressor(n_estimators=50, random_state=42)
price_model.fit(X, df['price'])

demand_model = RandomForestRegressor(n_estimators=50, random_state=42)
demand_model.fit(X, df['demand'])

def predict_price_demand(category_id, month, quantity=100):
    X_new = [[category_id, month, quantity]]
    price = round(float(price_model.predict(X_new)[0]), 2)
    demand_val = float(demand_model.predict(X_new)[0])
    if demand_val >= 1.5:
        demand = 'high'
        advice_en = 'High demand! List more quantity and price slightly higher.'
        advice_kn = 'ಹೆಚ್ಚು ಬೇಡಿಕೆ! ಹೆಚ್ಚು ಪ್ರಮಾಣವನ್ನು ಪಟ್ಟಿ ಮಾಡಿ.'
    elif demand_val >= 0.7:
        demand = 'medium'
        advice_en = 'Moderate demand. Keep standard pricing.'
        advice_kn = 'ಮಧ್ಯಮ ಬೇಡಿಕೆ. ಸಾಮಾನ್ಯ ಬೆಲೆ ಇಡಿ.'
    else:
        demand = 'low'
        advice_en = 'Low demand. Consider reducing price.'
        advice_kn = 'ಕಡಿಮೆ ಬೇಡಿಕೆ. ಬೆಲೆ ಕಡಿಮೆ ಮಾಡಿ.'
    return {
        'suggested_price': price,
        'demand_level': demand,
        'advice_en': advice_en,
        'advice_kn': advice_kn
    }