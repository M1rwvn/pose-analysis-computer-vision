import cv2
import mediapipe as mp
import numpy as np
from enum import Enum

class BodyPart(Enum):
    NOSE = 0
    LEFT_SHOULDER = 11
    RIGHT_SHOULDER = 12
    LEFT_ELBOW = 13
    RIGHT_ELBOW = 14
    LEFT_WRIST = 15
    RIGHT_WRIST = 16
    LEFT_HIP = 23
    RIGHT_HIP = 24
    LEFT_KNEE = 25
    RIGHT_KNEE = 26
    LEFT_ANKLE = 27
    RIGHT_ANKLE = 28

class PoseDetector:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.mp_drawing = mp.solutions.drawing_utils

    def process_frame(self, frame):
        # Convert the BGR image to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process the frame and get pose landmarks
        results = self.pose.process(rgb_frame)
        
        # Draw the pose landmarks on the frame
        annotated_frame = frame.copy()
        if results.pose_landmarks:
            self.mp_drawing.draw_landmarks(
                annotated_frame,
                results.pose_landmarks,
                self.mp_pose.POSE_CONNECTIONS
            )
        
        return annotated_frame, results.pose_landmarks

    def get_landmark_coordinates(self, landmarks, image_shape):
        if not landmarks:
            return None
        
        coordinates = {}
        for idx, landmark in enumerate(landmarks.landmark):
            x = int(landmark.x * image_shape[1])
            y = int(landmark.y * image_shape[0])
            coordinates[idx] = (x, y)
        
        return coordinates

    def calculate_angle(self, a, b, c):
        """Calculate the angle between three points"""
        a = np.array(a)
        b = np.array(b)
        c = np.array(c)
        
        radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - np.arctan2(a[1]-b[1], a[0]-b[0])
        angle = np.abs(radians*180.0/np.pi)
        
        if angle > 180.0:
            angle = 360-angle
            
        return angle

class AdvancedPoseDetector:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles
        
    def process_frame(self, frame, detection_confidence=0.5, tracking_confidence=0.5, show_landmarks=True):
        with self.mp_pose.Pose(
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence,
            model_complexity=2
        ) as pose:
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = pose.process(rgb_frame)
            
            annotated_frame = frame.copy()
            if results.pose_landmarks and show_landmarks:
                self.mp_drawing.draw_landmarks(
                    annotated_frame,
                    results.pose_landmarks,
                    self.mp_pose.POSE_CONNECTIONS,
                    landmark_drawing_spec=self.mp_drawing_styles.get_default_pose_landmarks_style()
                )
            
            return annotated_frame, results.pose_landmarks
    
    def get_landmark_coordinates(self, landmarks, image_shape):
        if not landmarks:
            return None
            
        coordinates = {}
        for part in BodyPart:
            landmark = landmarks.landmark[part.value]
            x = int(landmark.x * image_shape[1])
            y = int(landmark.y * image_shape[0])
            visibility = landmark.visibility
            coordinates[part] = (x, y, visibility)
        
        return coordinates
    
    def calculate_angle(self, a, b, c):
        a = np.array(a[:2])  # تأخذ الإحداثيات x,y وتتجاهل visibility إذا موجود
        b = np.array(b[:2])
        c = np.array(c[:2])
        
        ba = a - b
        bc = c - b
        
        cosine_angle = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc))
        angle = np.arccos(cosine_angle)
        
        return np.degrees(angle)
    
    def calculate_slope(self, point1, point2):
        x1, y1 = point1[:2]
        x2, y2 = point2[:2]
        return (y2 - y1) / (x2 - x1 + 1e-6)  # تجنب القسمة على صفر