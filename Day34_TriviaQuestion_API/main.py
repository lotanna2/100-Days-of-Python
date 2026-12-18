from question_model import Question
from data import question_data
from quiz_brain import QuizBrain
from ui import QuizInterface

question_bank = []
for question in question_data:
    question_text = question["question"]
    question_answer = question["correct_answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)


quiz = QuizBrain(question_bank) # initializes the quiz with the list of questions
quiz_ui = QuizInterface(quiz) # creates an instance of the QuizInterface class and passes in the quiz instance to it, which allows the UI to access the quiz data and functionality


#while quiz.still_has_questions(): # still_has_questions() is a method that checks if there are still questions left in the list and it comes from the QuizBrain class in quiz_brain.py
#   quiz.next_question()

print("You've completed the quiz")
print(f"Your final score was: {quiz.score}/{quiz.question_number}")
