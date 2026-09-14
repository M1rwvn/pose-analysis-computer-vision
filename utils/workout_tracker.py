from datetime import datetime

class WorkoutTracker:
    def __init__(self):
        self.start_time = None
        self.current_stats = {
            "reps": 0,
            "good_reps": 0,
            "bad_reps": 0,
            "calories": 0,
            "duration": 0
        }
        self.workout_history = []
    
    def start_session(self):
        self.start_time = datetime.now()
        self.current_stats = {
            "reps": 0,
            "good_reps": 0,
            "bad_reps": 0,
            "calories": 0,
            "duration": 0
        }
    
    def update_stats(self, analysis_results):
        if not self.start_time:
            self.start_session()
        
        self.current_stats["duration"] = (datetime.now() - self.start_time).total_seconds()
        
        if analysis_results.get("current_rep", 0) > self.current_stats["reps"]:
            self.current_stats["reps"] += 1
            if analysis_results.get("is_good_rep", False):
                self.current_stats["good_reps"] += 1
            else:
                self.current_stats["bad_reps"] += 1
            
            # تقدير السعرات الحرارية (معادلة تقديرية)
            self.current_stats["calories"] = self.current_stats["reps"] * 0.5
    
    def get_current_metrics(self):
        metrics = {
            "التكرارات": self.current_stats["reps"],
            "التكرارات الجيدة": self.current_stats["good_reps"],
            "مدة التمرين (دقائق)": round(self.current_stats["duration"] / 60, 1),
            "السعرات الحرارية": self.current_stats["calories"]
        }
        return metrics
    
    def get_session_summary(self):
        return {
            **self.current_stats,
            "start_time": self.start_time.strftime("%Y-%m-%d %H:%M"),
            "end_time": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "score": self._calculate_score()
        }
    
    def _calculate_score(self):
        if self.current_stats["reps"] == 0:
            return 0
        return (self.current_stats["good_reps"] / self.current_stats["reps"]) * 100