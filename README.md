# Pose Correction System for Gym Exercises

An AI-powered system that uses computer vision to detect and correct human posture during common gym exercises.

## Features
- Real-time human pose estimation using MediaPipe
- Exercise-specific posture analysis
- Visual feedback for form correction
- Support for multiple exercises (squats, bicep curls, and more)

## Installation
1. Clone this repository
2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage
Run the main application:
```bash
streamlit run app.py
```

## Supported Exercises
- Squats
- Bicep Curls
- Lat Pulldowns (coming soon)

## Project Structure
- `app.py`: Main application file
- `utils/`: Helper functions and modules
  - `pose_estimation.py`: Pose detection and analysis
  - `exercise_analysis.py`: Exercise-specific form analysis
  - `feedback_system.py`: Feedback generation

## License
MIT License 