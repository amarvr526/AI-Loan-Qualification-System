def collect_answers(questions):

    answers = {}

    for question in questions:
        answer = input(question + "\n> ")
        answers[question] = answer

    return answers