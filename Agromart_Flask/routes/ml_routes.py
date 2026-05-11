from flask import Blueprint, jsonify, request
from ml.predict import predict_price_demand

ml_bp = Blueprint('ml', __name__)

@ml_bp.route('/ml/predict')
def predict():
    category_id = int(request.args.get('category_id', 1))
    month = int(request.args.get('month', 6))
    quantity = int(request.args.get('quantity', 100))
    result = predict_price_demand(category_id, month, quantity)
    return jsonify(result)