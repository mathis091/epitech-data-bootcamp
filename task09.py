from flask import Flask, jsonify, request
from task00 import make_dataframe
from task07 import get_price_per_sqm_stats
from task08 import get_monthly_activity

app = Flask(__name__)

df = make_dataframe("real_estate.csv")

@app.get('/analysis/price-per-sqm')
def prices_by_department():
    department = request.args.get('department')
    property_type = request.args.get('property_type')
    min_surface = request.args.get('min_surface', type=float)
    max_surface = request.args.get('max_surface', type=float)
    
    prices = get_price_per_sqm_stats(df, department, property_type,min_surface, max_surface)
    
    return jsonify(prices), 200

@app.get('/analysis/monthly-activity')
def monthly_activity():
    department = request.args.get('department')
    mutation_type = request.args.get('mutation_type')
    
    prices = get_monthly_activity(df, department, mutation_type)
    
    return jsonify(prices), 200

if __name__ == '__main__':
    app.run(debug=True)