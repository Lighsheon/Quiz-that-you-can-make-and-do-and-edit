import random

def choose_questions(questions, amount):
    return random.sample(questions, min(amount, len(questions)))

def check_answer(user_answer, correct_answer):
    return user_answer.strip().lower() == correct_answer.strip().lower()