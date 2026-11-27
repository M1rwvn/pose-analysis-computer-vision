# Pose Correction for Gym Exercises

A Streamlit app that watches you through the webcam, tracks body landmarks with MediaPipe, and gives live feedback on exercise form.

## The problem

Bad form in squats, curls and push-ups causes injuries, and most people train without a coach. This app measures joint angles from the camera feed and tells you what to fix.

## What it does

- Real-time pose estimation (MediaPipe) on the webcam stream.
- Form analysis for four exercises: Squat, Bicep Curl, Push-up, Lunge (`utils/exercise_analysis.py`).
- Visual and text feedback (`utils/feedback_system.py`), plus simple workout tracking and user profiles.

## Quick start

Needs Python 3.9-3.11 and a webcam.

```bash
git clone https://github.com/M1rwvn/pose-analysis-computer-vision
cd pose-analysis-computer-vision
pip install -r requirements.txt
streamlit run app.py
```

## Status and limits

- Angle thresholds are hand-set. They were not validated against a coach or a labelled dataset, so there is no accuracy figure to report.
- No tests and no screenshots yet. A short demo GIF would be the best next addition.
- `requirements.txt` pins `pygame` and `python-dotenv`, which are not imported by the app.
- Earlier README text listed Lat Pulldowns as "coming soon"; they are not in the code and were removed from the list.

See also [ifit-pose-analysis-ai](https://github.com/M1rwvn/ifit-pose-analysis-ai), a related fitness project.

## License

MIT, see `LICENSE`.
