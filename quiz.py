import quiz_tools

def read_questions():
    questions = []

    try:
        file = open("questions.txt", "r")

        for line in file:
            line = line.strip()

            if line == "":
                continue

            parts = line.split("|")

            if len(parts) != 2:
                print("Invalid question format found.")
                continue

            question = parts[0].strip()
            answer = parts[1].strip()

            if question == "" or answer == "":
                print("Empty question found.")
                continue

            questions.append([question, answer])

        file.close()

    except FileNotFoundError:
        print("questions.txt was not found.")

    return questions


while True:
    print()
    print("===== QUIZ SYSTEM =====")
    print("1. Start Quiz")
    print("2. Add Question")
    print("3. View Questions")
    print("4. Search Questions")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        questions = read_questions()

        if len(questions) == 0:
            print("There are no questions.")
        else:
            selected = quiz_tools.choose_questions(questions, 3)
            score = 0

            for item in selected:
                print()
                print(item[0])
                answer = input("Answer: ")

                if quiz_tools.check_answer(answer, item[1]):
                    print("Correct!")
                    score = score + 1
                else:
                    print("Incorrect!")
                    print("Correct answer:", item[1])

                print("Score:", score, "/", selected.index(item) + 1)

            print()
            print("Final Score:", score, "/", len(selected))

            file = open("quiz_results.txt", "a")
            file.write("Score: " + str(score) + "/" + str(len(selected)) + "\n")
            file.close()

    elif choice == "2":
        question = input("Enter question: ")
        answer = input("Enter answer: ")

        if question.strip() == "" or answer.strip() == "":
            print("Question and answer cannot be empty.")
        else:
            file = open("questions.txt", "a")
            file.write(question.strip() + "|" + answer.strip() + "\n")
            file.close()
            print("Question added.")

    elif choice == "3":
        questions = read_questions()

        if len(questions) == 0:
            print("There are no questions.")
        else:
            for item in questions:
                print("Question:", item[0])
                print("Answer:", item[1])
                print()

    elif choice == "4":
        questions = read_questions()
        search = input("Enter a word to search for: ").strip().lower()

        found = False

        for item in questions:
            if search in item[0].lower():
                print(item[0], "|", item[1])
                found = True

        if found == False:
            print("No questions found.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid menu choice.")