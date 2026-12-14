import random

# CONSTANTS
QUIT_WORD = "QUIT"
DONE_WORD = "DONE"
MENU_QUIT = "5"
TAB = "\t"

questions = []
answers = []

def enter_questions():
    questions.clear()
    answers.clear()
    while True:
        question = input("""Enter Question:
If Done, Enter DONE
""")
        if question == DONE_WORD:
            break
        else:
            answer = input("Answer to Question\n")
        questions.append(question)
        answers.append(answer)


def paste_questions():
    questions.clear()
    answers.clear()

    print("Paste your Quizlet questions below and type DONE on a new line.")
    # While loop for importing from quizlet study sets was AI Generated.
    while True:
        # Get the next line of pasted text
        line = input()

        # Check if the user is finished entering questions
        if line == DONE_WORD:
            break

        # Check if the line contains a tab separating the question and answer
        elif TAB in line:

            # Split the line into a question and answer at the tab
            # The 1 means only split at the first tab
            question, answer = line.split(TAB, 1)

            # Add the question and answer to their respective lists
            questions.append(question)
            answers.append(answer)

        else:
            # Let the user know if the line isn't formatted correctly
            print("Invalid format. Make sure your term and definition are separated by a tab and each set is on a seperate line.")

    print(f"Successfully imported {len(questions)} questions!")


def flashcard_mode():
    flashcards_q = questions.copy()
    flashcards_a = answers.copy()
    print("""Welcome to Flashcard Mode. Type the Answer to the Question. 
    Every Question Will Reappear Until it is Answered Correctly. Type QUIT at Any Time to End Early.""")
    while True:
        if len(flashcards_q) == 0:
            print("Good Work! You Learned Them All")
            break
        card_num = random.randint(0, len(flashcards_q) - 1)
        print("Question:")
        print(flashcards_q[card_num])
        guess = input("Answer: ")
        if guess == flashcards_a[card_num]:
            print("Correct!")
            del flashcards_q[card_num]
            del flashcards_a[card_num]
        elif guess == QUIT_WORD:
            break
        else:
            print("Incorrect!")
            print(f"The correct answer is: {flashcards_a[card_num]}")


def quiz_mode():
    quiz_q = questions.copy()
    quiz_a = answers.copy()
    wrong_q = []
    wrong_a = []
    wrong_g = []
    obtainable = len(questions)
    obtained = 0
    print("""Welcome to Quiz Mode. Type the Answer to Each Question. Each Question Will Appear Once.
Once Complete, You Will Recieve a Score and a List of Questions to Work on. Type QUIT at Any Time to End Early.""")
    while True:
        if len(quiz_q) == 0:
            print("Quiz Complete")
            score = (obtained / obtainable) * 100                
            print(f"You Got {obtained} Correct Out of {obtainable} Questions. That's a {score:.2f}%")
            if obtained == obtainable:
                print("Great Work! You Know Them All!")
            else:
                print("Work on These Ones")
                for n in range(len(wrong_q)):
                    print(wrong_q[n])
                    print(f"You Answered {wrong_g[n]}. The correct answer was {wrong_a[n]}.")
            break
        question_num = random.randint(0, len(quiz_q) - 1)
        print("Question:")
        print(quiz_q[question_num])
        guess = input("Answer: ")
        if guess == quiz_a[question_num]:
            obtained = obtained + 1
            del quiz_q[question_num]
            del quiz_a[question_num]
        elif guess == QUIT_WORD:
            break
        else:
            wrong_q.append(quiz_q.pop(question_num))
            wrong_a.append(quiz_a.pop(question_num))
            wrong_g.append(guess)


def menu():
    while True:
        print("""
    Choose an option:
    1. Flashcard Mode
    2. Quiz Mode
    Re-enter Questions
    3. Enter Questions Manually
    4. Paste from Quizlet
    5. Quit
    """)
        selection = input()
        if selection == "1" and len(questions) > 0:
            flashcard_mode()
        elif selection == "2" and len(questions) > 0:
            quiz_mode()
        elif selection == "3":
            enter_questions()
        elif selection == "4":
            paste_questions()
        elif selection == MENU_QUIT:
            return
        else:
            print("Invalid Selection")


def main():
    while True:
        print("""Welcome to the Flashcards and Quiz Study App
1. Enter Questions Manually
2. Paste From Quizlet
""")
        selection = input()
        if selection == "1":
            enter_questions()
            break
        elif selection == "2":
            paste_questions()
            break
        else:
            print("Invalid Selection")
    menu()


if __name__ == "__main__":
    main()