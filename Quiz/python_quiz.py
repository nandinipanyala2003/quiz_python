def display_lifelines(lifelines):
    print("Available Lifelines:")
    if lifelines["call_friend"]:
        print("  1. Call a Friend")
    if lifelines["audience_poll"]:
        print("  2. Audience Poll")
    if lifelines["fifty_fifty"]:
        print("  3. 50:50 (Eliminate 2 options)")
    print("  0. No Lifeline")

def get_lifeline_choice(lifelines):
    while True:
        choice = input("Choose a lifeline (1/2/3) or 0 to skip : ")
        if choice == "1" and lifelines["call_friend"]:
            lifelines["call_friend"] = False
            return "call_friend"
        elif choice == "2" and lifelines["audience_poll"]:
            lifelines["audience_poll"] = False
            return "audience_poll"
        elif choice == "3" and lifelines["fifty_fifty"]:
            lifelines["fifty_fifty"] = False
            return "fifty_fifty"
        elif choice == "0":
            return None
        else:
            print("Invalid or already used. Please choose another.")

def call_friend_lifeline(correct_option):
    print("CALL A FRIEND: Your friend believes the answer is", correct_option)

def audience_poll_lifeline(options, correct_option):
    print("AUDIENCE POLL RESULTS :")
    for option in options:
        if option[0] == correct_option:
            percent = "70%"
        else:
            percent = "10%"
        print(option, ":", percent)

def fifty_fifty_lifeline(options, correct_option):
    new_options = []
    for option in options:
        if option[0] == correct_option:
            new_options.append(option)
    for option in options:
        if option[0] != correct_option:
            new_options.append(option)
            break
    print("50:50 OPTIONS REMAINING :")
    for option in new_options:
        print(option)
    return new_options

def quiz_participant():
    print("Welcome to the Ultimate Python Quiz! 🎉")
    
    # Prize note at the start
    print("Prize Note:")
    print("  - Score 15: Gift 🎁")
    print("  - Score 14: Teddy Bear 🧸")
    print("  - Score 13: Chocolates 🍫")
    print("Answer all 15 questions to win exciting prizes! Let's begin.\n")
    
    name = input("Enter your name: ")
    print("Hello,", name, "! Let's start the quiz.")
    questions = [
        {"question": "What will '5 + 2 * 3' evaluate to in Python?",
         "options": ["A. 21", "B. 11", "C. 16", "D. 35"],
         "answer": "B"},
        {"question": "Which keyword is used to define a function in Python?",
         "options": ["A. function", "B. def", "C. func", "D. define"],
         "answer": "B"},
        {"question": "What does the 'and' operator do in Python conditions?",
         "options": ["A. Both must be true", "B. At least one is true", "C. Negates condition", "D. Checks equality"],
         "answer": "A"},
        {"question": "How many times will this loop run? for i in range(3): print(i)",
         "options": ["A. 2", "B. 3", "C. 4", "D. Infinite"],
         "answer": "B"},
        {"question": "What is the correct way to write an if statement checking if x is greater than 10?",
         "options": ["A. if x > 10:", "B. if x => 10:", "C. if (x > 10)", "D. if x =>= 10:"],
         "answer": "A"},
        {"question": "What will this code output?\n def greet():\n    print('Hello')\n greet()",
         "options": ["A. Hello", "B. greet", "C. Error", "D. Nothing"],
         "answer": "A"},
        {"question": "What is the output of: print(10 % 4)?",
         "options": ["A. 2", "B. 4", "C. 6", "D. 0"],
         "answer": "A"},
        {"question": "Which loop is used when the number of iterations is not known in advance?",
         "options": ["A. for loop", "B. while loop", "C. do-while loop", "D. switch loop"],
         "answer": "B"},
        {"question": "What does the '==' operator check?",
         "options": ["A. Assignment", "B. Equality", "C. Identity", "D. None of the above"],
         "answer": "B"},
        {"question": "Which symbol starts a comment in Python?",
         "options": ["A. #", "B. //", "C. <!--", "D. /*"],
         "answer": "A"},
        {"question": "How do you call a function named 'hello' in Python?",
         "options": ["A. call hello()", "B. hello()", "C. call(hello)", "D. func hello()"],
         "answer": "B"},
        {"question": "What is the output of this code?\n x = 5\n if x > 3:\n    print('Yes')\n else:\n    print('No')",
         "options": ["A. Yes", "B. No", "C. Error", "D. Nothing"],
         "answer": "A"},
        {"question": "What will the statement print(2 ** 4) output?",
         "options": ["A. 8", "B. 16", "C. 64", "D. Error"],
         "answer": "B"},
        {"question": "In Python, how do you start a while loop that runs as long as x is above zero?",
         "options": ["A. while x > 0:", "B. while (x > 0)", "C. while x > 0 {}", "D. while x > 0"],
         "answer": "A"},
        {"question": "What is output of bool(0) in Python?",
         "options": ["A. True", "B. False", "C. 0", "D. Error"],
         "answer": "B"}
    ]
    score = 0
    print("Note: 15 questions, maximum 15 points.")
    lifelines = {"call_friend": True, "audience_poll": True, "fifty_fifty": True}
    for i in range(len(questions)):
        q = questions[i]
        options = q["options"]

        # Show difficulty level
        if 1 <= i + 1 <= 5:
            difficulty = "Easy"
        elif 6 <= i + 1 <= 10:
            difficulty = "Medium"
        else:
            difficulty = "Hard"
        print(f"[Difficulty: {difficulty}]")

        print("Question", i + 1, ":", q["question"])
        for option in options:
            print(option)
        if lifelines["call_friend"] or lifelines["audience_poll"] or lifelines["fifty_fifty"]:
            display_lifelines(lifelines)
            used = get_lifeline_choice(lifelines)
            if used == "call_friend":
                call_friend_lifeline(q["answer"])
            elif used == "audience_poll":
                audience_poll_lifeline(options, q["answer"])
            elif used == "fifty_fifty":
                options = fifty_fifty_lifeline(options, q["answer"])
        while True:
            user_answer = input("Enter your answer (A/B/C/D): ").upper()
            found = False
            for option in options:
                if user_answer == option[0]:
                    found = True
            if found:
                break
            else:
                print("Invalid input. Please enter one of the visible options.")
        if user_answer == q["answer"]:
            print("Correct! ✅")
            score = score + 1
        else:
            print("Incorrect! The correct answer is", q["answer"], "❌")
    print("Quiz complete,", name + "!")
    print("Your total score is", score, "out of", len(questions))

    # Prize based on score
    if score == 15:
        print("🎁 Congratulations! You won a Gift!")
    elif score == 14:
        print("🧸 Congratulations! You won a Teddy Bear!")
    elif score == 13:
        print("🍫 Congratulations! You won Chocolates!")
    else:
        print("Thank you for participating! Keep trying for exciting prizes!")

def main():
    while True:
        n = input("Enter the number of participants: ")
        if n.isdigit() and int(n) > 0:
            n = int(n)
            break
        else:
            print("Please enter a positive integer.")
    for i in range(n):
        print("Participant", i + 1, "starting the quiz:")
        quiz_participant()
        print("  " + "-"*50 + "  ")

main()



