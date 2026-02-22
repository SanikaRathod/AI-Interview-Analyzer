# answer_checker.py

def check_answer(answer, keywords):
    """
    Checks if at least one keyword is present in the answer.
    """
    answer = answer.lower()
    for word in keywords:
        if word.lower() in answer:
            return True
    return False