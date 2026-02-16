from flask import Flask, jsonify, request
from task00 import make_dataframe
from task01 import get_departments
from task02 import get_towns
from task04 import get_prices

app = Flask(__name__)

df = make_dataframe("real_estate.csv")

@app.get('/departments')
def departments():
    departments = get_departments(df)

    return departments, 200

@app.get('/towns/<department>')
def towns(department):
    towns_list = get_towns(df, department)
    
    return towns_list, 200

@app.get('/prices/departments/<department>')
def prices_by_department(department):
    r_min = request.args.get('room_min', default=1, type=int)
    r_max = request.args.get('room_max', default=10, type=int)
    s_min = request.args.get('sq_min', default=20.0, type=float)
    s_max = request.args.get('sq_max', default=200.0, type=float)
    
    prices = get_prices(df, department, "777", r_min, r_max, s_min, s_max)
    
    return jsonify(prices), 200

@app.get('/prices/departments/<department>/towns/<town>')
def prices_by_town(department, town):
    r_min = request.args.get('room_min', default=1, type=int)
    r_max = request.args.get('room_max', default=10, type=int)
    s_min = request.args.get('sq_min', default=20.0, type=float)
    s_max = request.args.get('sq_max', default=200.0, type=float)
    
    prices = get_prices(df, department, town, r_min, r_max, s_min, s_max)
    
    return jsonify(prices), 200

if __name__ == '__main__':
    app.run(debug=True)