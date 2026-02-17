from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default='operator')  # 'admin', 'operator'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class VideoSource(db.Model):
    __tablename__ = 'video_sources'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    source_url = db.Column(db.String(255), nullable=False) # File path or RTSP URL
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Alert(db.Model):
    __tablename__ = 'alerts'
    
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    video_source_id = db.Column(db.Integer, db.ForeignKey('video_sources.id'))
    threat_level = db.Column(db.String(20), nullable=False) # 'NORMAL', 'SUSPICIOUS', 'CRITICAL'
    description = db.Column(db.String(255))
    detected_objects = db.Column(db.Text) # JSON string of objects [{'class': 'person', 'conf': 0.9}]
    frame_image_path = db.Column(db.String(255)) # Path to saved snapshot
    is_verified = db.Column(db.Boolean, default=False)
    feedback_status = db.Column(db.String(20), default='pending') # 'valid', 'false_positive', 'pending'

    def to_dict(self):
        return {
            'id': self.id,
            'timestamp': self.timestamp.isoformat(),
            'threat_level': self.threat_level,
            'description': self.description,
            'detected_objects': json.loads(self.detected_objects) if self.detected_objects else [],
            'frame_image_path': self.frame_image_path,
            'is_verified': self.is_verified,
            'feedback_status': self.feedback_status
        }

class DetectionLog(db.Model):
    __tablename__ = 'detection_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    video_source_id = db.Column(db.Integer, db.ForeignKey('video_sources.id'))
    class_name = db.Column(db.String(50))
    x_coord = db.Column(db.Float) # Normalized 0.0-1.0
    y_coord = db.Column(db.Float) # Normalized 0.0-1.0
    confidence = db.Column(db.Float)
