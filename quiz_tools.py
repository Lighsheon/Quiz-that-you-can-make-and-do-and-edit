import random

def choose_questions(questions):
    return random.sample(questions, 3)

def check_answer(answer, correct):
    return answer.strip().lower() == correct.strip().lower()