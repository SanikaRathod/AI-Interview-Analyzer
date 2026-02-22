# feedback.py

def generate_feedback(posture_score, tone, final_score):
    feedback = []

    if posture_score < 8:
        feedback.append("Sit straight and maintain professional posture.")

    if tone != "Positive":
        feedback.append("Speak confidently with a positive tone.")

    if final_score > 80:
        feedback.append("Excellent performance! You are interview ready.")
    elif final_score > 50:
        feedback.append("Good attempt. Some improvements needed.")
    else:
        feedback.append("Needs significant improvement.")

    return feedback