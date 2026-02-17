from flask import Blueprint, request, jsonify
from db.models import db, Alert

alert_bp = Blueprint('alerts', __name__)

@alert_bp.route('/', methods=['GET'])
def get_alerts():
    # Filter params
    threat = request.args.get('threat_level')
    
    query = Alert.query
    if threat:
        query = query.filter_by(threat_level=threat)
        
    alerts = query.order_by(Alert.timestamp.desc()).limit(100).all()
    return jsonify([a.to_dict() for a in alerts])

@alert_bp.route('/<int:alert_id>/feedback', methods=['POST'])
def submit_feedback(alert_id):
    data = request.get_json()
    status = data.get('status') # 'valid' or 'false_positive'
    
    alert = Alert.query.get_or_404(alert_id)
    alert.feedback_status = status
    alert.is_verified = True
    
    db.session.commit()
    
    # Trigger Feedback Loop saving
    # from ai.feedback_loop import FeedbackLoop
    # fb = FeedbackLoop()
    # fb.save_feedback(alert.frame_image_path, alert.description, status)
    
    return jsonify({'message': 'Feedback recorded'})
