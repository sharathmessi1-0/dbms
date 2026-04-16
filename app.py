from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import database as db

app = Flask(__name__, static_folder='../frontend', static_url_path='')
CORS(app)

db.init_db()


@app.route('/')
def index():
    return send_from_directory('../frontend', 'index.html')


@app.route('/api/dashboard')
def dashboard():
    return jsonify(db.get_dashboard_stats())


@app.route('/api/farmers', methods=['GET'])
def farmers():
    return jsonify(db.get_all_farmers())

@app.route('/api/farmers', methods=['POST'])
def add_farmer():
    d = request.json
    new_id = db.add_farmer(d['name'], d['email'], d.get('phone',''), d.get('address',''))
    return jsonify({'id': new_id, 'message': 'Farmer added'}), 201

@app.route('/api/farmers/<int:fid>', methods=['DELETE'])
def del_farmer(fid):
    db.delete_farmer(fid)
    return jsonify({'message': 'Deleted'})


@app.route('/api/farms', methods=['GET'])
def farms():
    return jsonify(db.get_all_farms())

@app.route('/api/farms', methods=['POST'])
def add_farm():
    d = request.json
    new_id = db.add_farm(d['farmer_id'], d['name'], d.get('location',''),
                         d.get('area_acres', 0), d.get('soil_type',''))
    return jsonify({'id': new_id, 'message': 'Farm added'}), 201

@app.route('/api/farms/<int:fid>', methods=['DELETE'])
def del_farm(fid):
    db.delete_farm(fid)
    return jsonify({'message': 'Deleted'})


@app.route('/api/crops', methods=['GET'])
def crops():
    return jsonify(db.get_all_crops())

@app.route('/api/crops', methods=['POST'])
def add_crop():
    d = request.json
    new_id = db.add_crop(d['farm_id'], d['crop_name'], d.get('variety',''),
                         d.get('planting_date',''), d.get('expected_harvest',''), d.get('notes',''))
    return jsonify({'id': new_id, 'message': 'Crop added'}), 201

@app.route('/api/crops/<int:cid>/status', methods=['PUT'])
def update_crop(cid):
    d = request.json
    db.update_crop_status(cid, d['status'], d.get('yield_kg'), d.get('actual_harvest'))
    return jsonify({'message': 'Updated'})

@app.route('/api/crops/<int:cid>', methods=['DELETE'])
def del_crop(cid):
    db.delete_crop(cid)
    return jsonify({'message': 'Deleted'})


@app.route('/api/weather', methods=['GET'])
def weather():
    farm_id = request.args.get('farm_id')
    return jsonify(db.get_weather(farm_id))

@app.route('/api/weather', methods=['POST'])
def add_weather():
    d = request.json
    new_id = db.add_weather(d['farm_id'], d.get('temperature_c'), d.get('humidity_pct'),
                            d.get('rainfall_mm', 0), d.get('wind_speed_kmh', 0), d.get('condition',''))
    return jsonify({'id': new_id, 'message': 'Weather record added'}), 201


@app.route('/api/sensors', methods=['GET'])
def sensors():
    return jsonify(db.get_all_sensors())

@app.route('/api/sensors', methods=['POST'])
def add_sensor():
    d = request.json
    new_id = db.add_sensor(d['farm_id'], d['sensor_type'], d.get('location',''), d.get('installed_at',''))
    return jsonify({'id': new_id, 'message': 'Sensor added'}), 201

@app.route('/api/sensors/readings', methods=['GET'])
def sensor_readings():
    return jsonify(db.get_latest_readings())

@app.route('/api/sensors/readings', methods=['POST'])
def add_reading():
    d = request.json
    new_id = db.add_sensor_reading(d['sensor_id'], d['value'], d['unit'])
    return jsonify({'id': new_id, 'message': 'Reading recorded'}), 201


@app.route('/api/inventory', methods=['GET'])
def inventory():
    return jsonify(db.get_all_inventory())

@app.route('/api/inventory', methods=['POST'])
def add_inventory():
    d = request.json
    new_id = db.add_inventory_item(d['farm_id'], d['item_name'], d['category'],
                                   d['quantity'], d['unit'], d.get('reorder_level', 0))
    return jsonify({'id': new_id, 'message': 'Item added'}), 201

@app.route('/api/inventory/<int:iid>/transaction', methods=['POST'])
def inventory_txn(iid):
    d = request.json
    db.update_inventory(iid, d['txn_type'], d['quantity'], d.get('notes',''))
    return jsonify({'message': 'Transaction recorded'})


@app.route('/api/reports/crop-yield')
def report_yield():
    return jsonify(db.get_crop_yield_report())

@app.route('/api/reports/weather-summary')
def report_weather():
    return jsonify(db.get_weather_summary())

@app.route('/api/reports/inventory')
def report_inventory():
    return jsonify(db.get_inventory_report())


if __name__ == '__main__':
    app.run(debug=True, port=5000)