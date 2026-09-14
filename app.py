import streamlit as st
import cv2
import numpy as np
from utils.pose_estimation import PoseDetector
from utils.exercise_analysis import ExerciseAnalyzer, ExerciseType
from utils.feedback_system import FeedbackSystem

def main():
    st.title("Pose Correction System for Gym Exercises")

    # Initialize persistent state
    if "running" not in st.session_state:
        st.session_state.running = False
    if "cap" not in st.session_state:
        st.session_state.cap = None
    if "pose_detector" not in st.session_state:
        st.session_state.pose_detector = PoseDetector()
    if "exercise_analyzer" not in st.session_state:
        st.session_state.exercise_analyzer = ExerciseAnalyzer()
    if "feedback_system" not in st.session_state:
        st.session_state.feedback_system = FeedbackSystem()

    pose_detector = st.session_state.pose_detector
    exercise_analyzer = st.session_state.exercise_analyzer
    feedback_system = st.session_state.feedback_system

    # Sidebar for exercise selection
    exercise = st.sidebar.selectbox(
        "Select Exercise",
        [e.value for e in ExerciseType]
    )

    # Camera control callbacks
    def start_camera():
        st.session_state.running = True
        if st.session_state.cap is None:
            st.session_state.cap = cv2.VideoCapture(0)

    def stop_camera():
        st.session_state.running = False
        if st.session_state.cap is not None:
            st.session_state.cap.release()
            st.session_state.cap = None

    # Start/Stop buttons
    st.sidebar.button("Start Camera", on_click=start_camera)
    st.sidebar.button("Stop Camera", on_click=stop_camera)

    # Placeholder for the video feed
    video_placeholder = st.empty()

    # One-frame processing per run to allow UI interaction
    if st.session_state.running:
        if st.session_state.cap is None:
            st.session_state.cap = cv2.VideoCapture(0)

        ret, frame = st.session_state.cap.read()
        if not ret:
            st.error("Failed to access camera")
            stop_camera()
        else:
            annotated_frame, landmarks = pose_detector.process_frame(frame)
            coordinates = pose_detector.get_landmark_coordinates(landmarks, frame.shape)

            # Ensure correct enum type for analyzer
            selected_exercise = ExerciseType(exercise) if isinstance(exercise, str) else exercise

            analysis_results = exercise_analyzer.analyze_exercise(
                selected_exercise,
                landmarks,
                coordinates,
                feedback_level="medium",
                show_angles=True
            )

            feedback_system.update_feedback(analysis_results["feedback"])
            final_frame = feedback_system.display_feedback(annotated_frame, analysis_results["feedback"])

            video_placeholder.image(final_frame, channels="BGR")

            if analysis_results["current_rep"] > 0:
                performance = exercise_analyzer.get_performance_summary()
                st.sidebar.metric("Good Reps", performance["good_reps"])
                st.sidebar.metric("Total Reps", performance["total_reps"])
                st.sidebar.metric("Score", f"{performance['score']}%")

        # Trigger next frame and allow UI events to be processed
        st.experimental_rerun()

    # Display feedback history
    st.sidebar.subheader("Feedback History")
    feedback_history = feedback_system.get_feedback_history()
    if feedback_history:
        for feedback in feedback_history:
            st.sidebar.text(feedback)
    if st.sidebar.button("Clear History"):
        feedback_system.clear_feedback_history()
        st.experimental_rerun()

if __name__ == "__main__":
    main()