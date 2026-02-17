from flask import Blueprint, jsonify
from db.models import db, Alert
from sqlalchemy import func

analytics_bp = Blueprint('analytics', __name__)

@analytics_bp.route('/summary', methods=['GET'])
def get_summary():
    total_alerts = Alert.query.count()
    critical_alerts = Alert.query.filter_by(threat_level='CRITICAL').count()
    suspicious_alerts = Alert.query.filter_by(threat_level='SUSPICIOUS').count()
    
    return jsonify({
        'total': total_alerts,
        'critical': critical_alerts,
        'suspicious': suspicious_alerts
    })

@analytics_bp.route('/heatmap', methods=['GET'])
def get_heatmap_data():
    # Mock heatmap data for frontend
    # In real app, we'd aggregate coordinates from Detection objects
    return jsonify({
        'z': [[1, 20, 30], [20, 1, 60], [30, 60, 1]], # Example 2D array
        'x': ['Zone A', 'Zone B', 'Zone C'],
        'y': ['Zone A', 'Zone B', 'Zone C']
    })
