# scoring.py
from analysis.answer_checker import check_answer

def calculate_score(answer, keywords, posture_score):
    """
    Returns a final score based on correctness, word count, and posture.
    """
    if not check_answer(answer, keywords):
        return 0

    words = len(answer.split())
    if words >= 15:
        base_score = 100
    elif words >= 8:
        base_score = 70
    else:
        base_score = 50

    final_score = int(base_score * 0.9 + posture_score * 1)
    return final_score