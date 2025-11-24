import random

def generate_differentiation_question():
    power = random.randint(1, 9)
    coefficient = random.randint(1, 30)
    question = f"Differentiate: {coefficient}x**{power}"
    answer = f"{coefficient * power}x**{power - 1}"
    if power - 1 == 0:
        answer = str(coefficient * power)
    elif power - 1 == 1:
        answer = f"{coefficient * power}x"
    return question, answer

def generate_integration_question():
    power = random.randint(1, 9) 
    coefficient = random.randint(1, 10)
    question = f"Integrate: {coefficient}x**{power}"
    new_power = power + 1
    answer = f"({coefficient}/{new_power})x**{new_power} + C"
    if coefficient % new_power == 0:
        answer = f"{coefficient // new_power}x**{new_power} + C"
    return question, answer

def create_full_question_bank(num_questions=100):
    question_bank = []
    for _ in range(num_questions // 2):
        question_bank.append(generate_differentiation_question())
        question_bank.append(generate_integration_question())
    random.shuffle(question_bank)
    return question_bank[:num_questions]

def run_quiz(question_bank, num_quiz_questions=5):
    selected_questions = random.sample(question_bank, num_quiz_questions)
    correct=0
    score = 0
    print("welcome to the calculus quiz.")
    print("answer the following five questions. ")
    print("for every correct answer you will be awarded 2 marks in your score")
    print("for every wrong answer you will be deducted 1 mark from your score ")
    print("instructions: for diffrentiation answer should be in this format: constx**power ")
    print("               for integration answer should be in this format: (numerator/power)x**power + C ")
    print("                                                                  or constx**power + C ")

    for i, (question, correct_answer) in enumerate(selected_questions):
        print(f"Question {i + 1}: {question}")
        user_answer = input("Your answer: ").strip()

        normalized_user_answer = user_answer.replace(" ", "").lower()
        normalized_correct_answer = correct_answer.replace(" ", "").lower()

        if normalized_user_answer == normalized_correct_answer:
            print("Correct!\n")
            score += 2
            correct+=1
        else:
            print(f"Incorrect. The correct answer was: {correct_answer}\n")
            score -= 1
    print(f"Quiz finished! Your correct answers are {correct} out of {num_quiz_questions}")
    print(f"Your score is {score}")

if __name__ == "__main__":
    full_question_bank = create_full_question_bank(100)
    run_quiz(full_question_bank, num_quiz_questions=5)
    