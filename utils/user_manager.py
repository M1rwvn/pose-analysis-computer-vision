import json
import os
from datetime import datetime

class UserManager:
    def __init__(self):
        self.users_dir = "user_data"
        os.makedirs(self.users_dir, exist_ok=True)
    
    def load_user(self, user_id):
        file_path = f"{self.users_dir}/{user_id}.json"
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                return json.load(f)
        return None
    
    def create_user(self, user_id, name=""):
        user_data = {
            "id": user_id,
            "name": name,
            "join_date": datetime.now().strftime("%Y-%m-%d"),
            "workouts": []
        }
        self._save_user(user_id, user_data)
        return user_data
    
    def save_workout(self, user_id, exercise_type, workout_data):
        user_data = self.load_user(user_id) or self.create_user(user_id)
        
        workout_record = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "exercise": exercise_type,
            "duration": workout_data.get("duration", 0),
            "reps": workout_data.get("total_reps", 0),
            "good_reps": workout_data.get("good_reps", 0),
            "score": workout_data.get("score", 0),
            "feedback": workout_data.get("feedback", [])
        }
        
        user_data["workouts"].append(workout_record)
        self._save_user(user_id, user_data)
    
    def get_user_history(self, user_id):
        user_data = self.load_user(user_id)
        return user_data.get("workouts", []) if user_data else []
    
    def _save_user(self, user_id, data):
        with open(f"{self.users_dir}/{user_id}.json", 'w') as f:
            json.dump(data, f, indent=2)