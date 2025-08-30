# write a question answer program 

questions = ("What is the capital of India?",
             "Find the next number in the sequence: 2, 6, 12, 20, ?",
             "Which of the following is a water-soluble vitamin?",
             "Who is the current President of India (as of July 2025)?",
             "Are let, var, const hoisted?")

options = (("A. Delhi","B. Punjab","C. Canada","D. Goa"),
           ("A. 28","B. 30","C. 32","D. 23"),
           ("A. Vitamin A","B. Vitamin D","C. Vitamin C","D. Vitamin E"),
           ("A. Ram Nath Kovind","B. Droupadi Murmu","C. Narendra Modi","D. Amit Shah"),
           ("A. yes","B. No","C. yes, but let and const in Temporal dead zone","D. All"))
answers = ("A", "B", "C", "B","C")

guesses = []
score = 0
question_no = 0
for question in questions:
    print("----------------")
    print(question)
    for option in options[question_no]:
        print(option)
    guess = input("Enter (A, B, C, D): ")
    guesses.append(guess)
    if guess.upper() == answers[question_no]:
        score += 1
        print("Correct!!!!")
    else:
        print(f"Incorrect!!! {answers[question_no]} is the correct answer")
    question_no += 1

print("------------------------")
print("        RESULT          ")
print("------------------------")

print("Correct Answers are:")
for ans in answers:
    print(ans,end=" ")

print("Your guesses:")
for guess in guesses:
    print(guess,end=" ")

total = (score/len(questions))*100
print(f"Your score is: {int(total)}%")