# This module would handle saving "hard examples" for retraining.

import os
import shutil
from datetime import datetime

class FeedbackLoop:
    def __init__(self, data_dir='data/feedback'):
        self.data_dir = data_dir
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
            
    def save_feedback(self, image_path, original_alert, feedback_type):
        """
        Moves the image to a training dataset folder primarily.
        feedback_type: 'valid' (True Positive) or 'false_positive'
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.basename(image_path)
        
        target_dir = os.path.join(self.data_dir, feedback_type)
        if not os.path.exists(target_dir):
            os.makedirs(target_dir)
            
        # Copy image
        try:
            shutil.copy(image_path, os.path.join(target_dir, f"{timestamp}_{filename}"))
            
            # Save metadata/label info
            label_file = os.path.join(target_dir, f"{timestamp}_{filename}.txt")
            with open(label_file, 'w') as f:
                f.write(f"Original Alert: {original_alert}\n")
                f.write(f"Confirmed as: {feedback_type}\n")
                
            return True
        except Exception as e:
            print(f"Error saving feedback: {e}")
            return False
