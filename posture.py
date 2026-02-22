# posture.py
import cv2
import mediapipe as mp

mp_pose = mp.solutions.pose
pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)

def analyze_posture(frame):
    """
    Returns a posture score between 0-10
    """
    img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(img_rgb)
    score = 10

    if results.pose_landmarks:
        lm = results.pose_landmarks.landmark
        left_shoulder = lm[mp_pose.PoseLandmark.LEFT_SHOULDER.value]
        right_shoulder = lm[mp_pose.PoseLandmark.RIGHT_SHOULDER.value]
        shoulder_diff = abs(left_shoulder.y - right_shoulder.y)
        if shoulder_diff > 0.1:
            score -= 3

        left_ear = lm[mp_pose.PoseLandmark.LEFT_EAR.value]
        right_ear = lm[mp_pose.PoseLandmark.RIGHT_EAR.value]
        head_tilt = abs(left_ear.y - right_ear.y)
        if head_tilt > 0.05:
            score -= 2

    return max(score, 0)