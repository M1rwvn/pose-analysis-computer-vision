import numpy as np
from enum import Enum
from .pose_estimation import PoseDetector

class ExerciseType(Enum):
    SQUAT = "Squat"
    BICEP_CURL = "Bicep Curl"
    PUSHUP = "Push-up"
    LUNGE = "Lunge"

class ExerciseAnalyzer:
    def __init__(self):
        self.pose_detector = PoseDetector()
        self.rep_count = 0
        self.rep_state = None
        self.performance_stats = {
            'good_reps': 0,
            'bad_reps': 0,
            'total_reps': 0,
            'feedback_history': []
        }
    
    def analyze_exercise(self, exercise_name, landmarks, coordinates, feedback_level="medium", show_angles=False):
        if not landmarks or not coordinates:
            return {
                'feedback': ["No pose detected. Please ensure you are visible in the frame."],
                'angles': []
            }
        
        # Accept either string labels or ExerciseType enum
        if isinstance(exercise_name, ExerciseType):
            exercise_type = exercise_name
        elif isinstance(exercise_name, str):
            exercise_type = ExerciseType(exercise_name)
        else:
            raise ValueError("Unsupported exercise identifier")
        feedback = []
        angles_to_show = []
        
        if exercise_type == ExerciseType.SQUAT:
            analysis_results = self._analyze_squat(coordinates, feedback_level)
        elif exercise_type == ExerciseType.BICEP_CURL:
            analysis_results = self._analyze_bicep_curl(coordinates, feedback_level)
        elif exercise_type == ExerciseType.PUSHUP:
            analysis_results = self._analyze_pushup(coordinates, feedback_level)
        elif exercise_type == ExerciseType.LUNGE:
            analysis_results = self._analyze_lunge(coordinates, feedback_level)
        
        feedback.extend(analysis_results['feedback'])
        angles_to_show.extend(analysis_results.get('angles', []))
        
        # Update performance stats
        self._update_performance_stats(analysis_results['is_good_rep'])
        
        return {
            'feedback': feedback,
            'angles': angles_to_show if show_angles else [],
            'is_good_rep': analysis_results['is_good_rep'],
            'current_rep': self.performance_stats['total_reps']
        }
    
    def _analyze_squat(self, coordinates, feedback_level):
        feedback = []
        angles = []
        is_good_rep = True
        
        # Knee angles
        left_knee_angle = self.pose_detector.calculate_angle(
            coordinates[23],  # Left hip
            coordinates[25],  # Left knee
            coordinates[27]   # Left ankle
        )
        
        right_knee_angle = self.pose_detector.calculate_angle(
            coordinates[24],  # Right hip
            coordinates[26],  # Right knee
            coordinates[28]   # Right ankle
        )
        
        angles.append(("Left Knee", left_knee_angle, coordinates[25][:2]))
        angles.append(("Right Knee", right_knee_angle, coordinates[26][:2]))
        
        # Depth analysis
        if min(left_knee_angle, right_knee_angle) < 70:
            feedback.append("Too deep! This might hurt your knees")
            is_good_rep = False
        elif max(left_knee_angle, right_knee_angle) > 140:
            feedback.append("Not deep enough - try going lower")
            is_good_rep = False
        
        # Knee alignment
        knee_toe_alignment_left = coordinates[25][0] - coordinates[27][0]
        knee_toe_alignment_right = coordinates[26][0] - coordinates[28][0]
        
        if knee_toe_alignment_left > 50:
            feedback.append("Left knee is too far forward")
            is_good_rep = False
        if knee_toe_alignment_right < -50:
            feedback.append("Right knee is too far forward")
            is_good_rep = False
        
        # Back straightness
        shoulder_hip_angle = self.pose_detector.calculate_angle(
            coordinates[11],  # Left shoulder
            coordinates[23],  # Left hip
            coordinates[25]   # Left knee
        )
        
        if shoulder_hip_angle < 160:
            feedback.append("Keep your back straight")
            is_good_rep = False
        
        return {
            'feedback': feedback,
            'angles': angles,
            'is_good_rep': is_good_rep
        }
    
    def _analyze_bicep_curl(self, coordinates, feedback_level):
        feedback = []
        angles = []
        is_good_rep = True
        
        # Elbow angles
        left_elbow_angle = self.pose_detector.calculate_angle(
            coordinates[11],  # Left shoulder
            coordinates[13],  # Left elbow
            coordinates[15]   # Left wrist
        )
        
        right_elbow_angle = self.pose_detector.calculate_angle(
            coordinates[12],  # Right shoulder
            coordinates[14],  # Right elbow
            coordinates[16]   # Right wrist
        )
        
        angles.append(("Left Elbow", left_elbow_angle, coordinates[13][:2]))
        angles.append(("Right Elbow", right_elbow_angle, coordinates[14][:2]))
        
        # Range of motion
        if max(left_elbow_angle, right_elbow_angle) > 160:
            feedback.append("Fully extend your arms at the bottom")
            is_good_rep = False
        elif min(left_elbow_angle, right_elbow_angle) < 30:
            feedback.append("Don't curl too high - stop at shoulder level")
            is_good_rep = False
        
        # Elbow position
        if abs(coordinates[13][0] - coordinates[11][0]) > 50:
            feedback.append("Keep your left elbow close to your body")
            is_good_rep = False
        if abs(coordinates[14][0] - coordinates[12][0]) > 50:
            feedback.append("Keep your right elbow close to your body")
            is_good_rep = False
        
        return {
            'feedback': feedback,
            'angles': angles,
            'is_good_rep': is_good_rep
        }
    
    def _analyze_pushup(self, coordinates, feedback_level):
        # Placeholder for push-up analysis
        return {
            'feedback': ["Push-up analysis coming soon"],
            'angles': [],
            'is_good_rep': True
        }
    
    def _analyze_lunge(self, coordinates, feedback_level):
        # Placeholder for lunge analysis
        return {
            'feedback': ["Lunge analysis coming soon"],
            'angles': [],
            'is_good_rep': True
        }
    
    def _update_performance_stats(self, is_good_rep):
        self.performance_stats['total_reps'] += 1
        if is_good_rep:
            self.performance_stats['good_reps'] += 1
        else:
            self.performance_stats['bad_reps'] += 1
    
    def get_performance_summary(self):
        if self.performance_stats['total_reps'] == 0:
            return {
                'score': 0,
                'feedback': "Not enough data"
            }
        
        score = (self.performance_stats['good_reps'] / self.performance_stats['total_reps']) * 100
        return {
            'score': round(score, 1),
            'good_reps': self.performance_stats['good_reps'],
            'bad_reps': self.performance_stats['bad_reps'],
            'total_reps': self.performance_stats['total_reps']
        }