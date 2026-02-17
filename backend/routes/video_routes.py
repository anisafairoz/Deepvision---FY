import os
import cv2
import time
import threading
from flask import Blueprint, request, jsonify, Response, current_app
from ai.yolo_inference import YOLOModel
from ai.threat_classifier import ThreatClassifier
from db.models import db, Alert, VideoSource
import json

video_bp = Blueprint('video', __name__)

class CameraManager:
    def __init__(self):
        self.video_source = 0
        self.is_running = False
        self.thread = None
        self.lock = threading.Lock()
        self.current_frame_bytes = None
        self.ai_model = YOLOModel()
        self.last_alert_time = 0
        
        # Placeholder for 'Nothing' frame
        self.placeholder_frame = self._create_placeholder()

    def _create_placeholder(self):
        # Create a black image as placeholder
        import numpy as np
        img = np.zeros((480, 640, 3), dtype=np.uint8)
        cv2.putText(img, "Camera Starting...", (200, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        ret, buffer = cv2.imencode('.jpg', img)
        return buffer.tobytes()

    def start_camera(self, app_context_provider):
        if self.is_running:
            return
            
        self.is_running = True
        # We need the real app object to create contexts in the thread
        # Flask's current_app is a proxy, so we pass the main app instance or use a generator
        # For simplicity, we will assume we can use app_context inside if needed, 
        # but passing the actual app instance is safer.
        # However, accessing 'current_app' inside a thread works IF we push a context.
        # But 'current_app' belongs to the request thread.
        # Solution: We will pass `current_app._get_current_object()`
        
        real_app = app_context_provider
        
        self.thread = threading.Thread(target=self._capture_loop, args=(real_app,))
        self.thread.daemon = True
        self.thread.start()
        print("Camera Manager: Thread Started")

    def stop_camera(self):
        self.is_running = False
        if self.thread:
            self.thread.join(timeout=2.0)
        self.thread = None
        print("Camera Manager: Thread Stopped")

    def set_source(self, source):
        with self.lock:
            self.video_source = source

    def get_frame(self):
        if self.current_frame_bytes:
            return self.current_frame_bytes
        return self.placeholder_frame

    def _capture_loop(self, app):
        active_source = self.video_source
        cap = cv2.VideoCapture(active_source)
        
        print(f"Camera Manager: Opening source {active_source}")
        
        # database operations require application context.
        # We push the context once for the thread's lifetime.
        with app.app_context():
            try:
                while self.is_running:
                    # Check for source change
                    if self.video_source != active_source:
                        with self.lock:
                            active_source = self.video_source
                        cap.release()
                        cap = cv2.VideoCapture(active_source)
                        print(f"Camera Manager: Switched to {active_source}")

                    if not cap.isOpened():
                        # Attempt to reconnect or wait
                        time.sleep(0.5)
                        cap.open(active_source)
                        continue

                    success, frame = cap.read()
                    if not success:
                        if isinstance(active_source, str):
                            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                            continue
                        else:
                            # Webcam failure?
                            time.sleep(0.1)
                            continue
                    
                    # --- AI Processing ---
                    detections = self.ai_model.predict(frame)
                    threat, details = ThreatClassifier.classify(detections)
                    
                    if threat in ['SUSPICIOUS', 'CRITICAL']:
                        current_time = time.time()
                        # Debounce 2.0s
                        if current_time - self.last_alert_time > 2.0:
                            try:
                                alert = Alert(
                                    threat_level=threat,
                                    description=f"Detected {len(detections)} objects. {details}",
                                    detected_objects=json.dumps(detections),
                                    is_verified=False,
                                    video_source_id=1 if isinstance(active_source, int) else None
                                )
                                db.session.add(alert)
                                db.session.commit()
                                print(f"Alert Saved: {threat}")
                                self.last_alert_time = current_time
                            except Exception as e:
                                print(f"Error saving alert: {e}")
                                db.session.rollback()

                    annotated_frame = self.ai_model.draw_bboxes(frame, detections)
                    ret, buffer = cv2.imencode('.jpg', annotated_frame)
                    
                    if ret:
                        self.current_frame_bytes = buffer.tobytes()
                    
                    # Small sleep to limit CPU usage if needed, or let it run free
                    time.sleep(0.01) 

            finally:
                if cap:
                    cap.release()
                print("Camera Manager: Resources Released")

# Global Singleton
camera_manager = CameraManager()

@video_bp.route('/feed')
def video_feed():
    if not camera_manager.is_running:
        return "Camera is off", 404
        
    def generate():
        while camera_manager.is_running:
            frame = camera_manager.get_frame()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
            # Limit streaming FPS manually to prevent browser choke
            time.sleep(0.04) # ~25 FPS
            
    return Response(generate(), mimetype='multipart/x-mixed-replace; boundary=frame')

@video_bp.route('/start', methods=['POST'])
def start_camera():
    # Pass the real app object 
    camera_manager.start_camera(current_app._get_current_object())
    return jsonify({'message': 'Camera started'})

@video_bp.route('/stop', methods=['POST'])
def stop_camera():
    camera_manager.stop_camera()
    return jsonify({'message': 'Camera stopped'})

@video_bp.route('/upload', methods=['POST'])
def upload_video():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
        
    filename = file.filename
    save_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    if not os.path.exists(current_app.config['UPLOAD_FOLDER']):
        os.makedirs(current_app.config['UPLOAD_FOLDER'])
        
    file.save(save_path)
    
    # Update manager
    camera_manager.set_source(save_path)
    # Ensure it's running
    if not camera_manager.is_running:
        camera_manager.start_camera(current_app._get_current_object())
    
    return jsonify({'message': 'Video uploaded and feed switched', 'path': save_path})

@video_bp.route('/reset', methods=['POST'])
def reset_feed():
    camera_manager.set_source(0)
    if not camera_manager.is_running:
         camera_manager.start_camera(current_app._get_current_object())
    return jsonify({'message': 'Feed reset to live webcam'})
