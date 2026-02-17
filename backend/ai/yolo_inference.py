from ultralytics import YOLO
import cv2
import numpy as np
import os
from flask import current_app

class YOLOModel:
    def __init__(self, model_path=None):
        self.model_path = model_path or 'yolov8n.pt'
        self.model = None
    
    def load_model(self):
        if not self.model:
            print(f"Loading YOLO model from {self.model_path}...")
            # Ensure model exists or download it
            self.model = YOLO(self.model_path)
    
    def predict(self, frame, conf=0.5):
        if not self.model:
            self.load_model()
        
        # Run inference
        results = self.model(frame, conf=conf)
        detections = []
        
        for r in results:
            boxes = r.boxes
            for box in boxes:
                cls_id = int(box.cls[0])
                class_name = self.model.names[cls_id]
                confidence = float(box.conf[0])
                xyxy = box.xyxy[0].tolist()
                
                detections.append({
                    "class": class_name,
                    "conf": confidence,
                    "bbox": xyxy
                })
        return detections

    def draw_bboxes(self, frame, detections):
        """
        Draws bounding boxes on a frame safely.
        """
        img = frame.copy()
        for det in detections:
            x1, y1, x2, y2 = map(int, det['bbox'])
            label = f"{det['class']} {det['conf']:.2f}"
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 0, 255), 2)
            cv2.putText(img, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
        return img
