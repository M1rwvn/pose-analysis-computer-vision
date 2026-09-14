import cv2
import numpy as np
from datetime import datetime

class InteractiveFeedbackSystem:
    def __init__(self):
        self.feedback_history = []
        self.current_feedback = []
        self.audio_feedback_enabled = True
        self.feedback_strength = 0.7  # بين 0 و 1
    
    def display_feedback(self, frame, feedback_messages, angles=None):
        height, width = frame.shape[:2]
        
        # طبقة شفافة للخلفية
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (width, 120), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)
        
        # عرض الملاحظات
        if feedback_messages:
            for i, message in enumerate(feedback_messages[:3]):  # عرض أول 3 ملاحظات فقط
                y_pos = 30 + (i * 30)
                cv2.putText(frame, message, (10, y_pos), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, 
                           (0, 255, 0) if "جيد" in message else (0, 0, 255), 
                           2, cv2.LINE_AA)
        else:
            cv2.putText(frame, "أداء ممتاز!", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        
        # عرض الزوايا إذا كانت متوفرة
        if angles:
            for name, angle, pos in angles:
                x, y = pos
                cv2.putText(frame, f"{name}: {int(angle)}°", (x - 30, y - 10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # إضافة مؤشر الأداء
        performance_bar = int(width * self.feedback_strength)
        cv2.rectangle(frame, (0, height - 20), (performance_bar, height), (0, 255, 0), -1)
        cv2.rectangle(frame, (performance_bar, height - 20), (width, height), (50, 50, 50), -1)
        
        return frame
    
    def add_feedback(self, message, level="info"):
        timestamp = datetime.now().strftime("%H:%M:%S")
        entry = {
            "time": timestamp,
            "message": message,
            "level": level
        }
        self.feedback_history.append(entry)
        self.current_feedback.append(entry)
        
        if self.audio_feedback_enabled and level == "warning":
            self._play_audio_alert()
    
    def _play_audio_alert(self):
        # يمكن تنفيذ تشغيل صوت تحذيري هنا
        pass
    
    def get_recent_feedback(self, count=5):
        return self.feedback_history[-count:]
    
    def clear_feedback(self):
        self.current_feedback = []
    
    def save_feedback_history(self, user_id):
        # يمكن تنفيذ حفظ سجل الملاحظات للمستخدم
        pass

class FeedbackSystem:
    def __init__(self):
        self.feedback_history = []
        self.current_feedback = []

    def update_feedback(self, new_feedback):
        self.current_feedback = new_feedback
        if new_feedback:
            self.feedback_history.extend(new_feedback)

    def display_feedback(self, frame, feedback):
        """Display feedback on the video frame"""
        height, width = frame.shape[:2]
        
        # Create a semi-transparent overlay
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (width, 100), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.5, frame, 0.5, 0, frame)
        
        # Display feedback messages
        if feedback:
            for i, message in enumerate(feedback):
                y_position = 30 + (i * 25)
                cv2.putText(frame, message, (10, y_position),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        else:
            cv2.putText(frame, "Good form!", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        return frame

    def get_feedback_history(self):
        return self.feedback_history

    def clear_feedback_history(self):
        self.feedback_history = []