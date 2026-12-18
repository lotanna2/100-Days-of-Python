import html # used to convert HTML entities to their corresponding characters

class QuizBrain: # this class is responsible for managing the quiz logic, including keeping track of the current question, checking answers, and updating the score

    def __init__(self, q_list): # takes in a list of questions
        self.question_number = 0
        self.score = 0
        self.question_list = q_list
        self.current_question = None

    def still_has_questions(self): # returns True if there are still questions left in the list, otherwise returns False
        return self.question_number < len(self.question_list)

    def next_question(self): # asks the next question in the list and checks the answer
        self.current_question = self.question_list[self.question_number] # 
        self.question_number += 1
        q_text = html.unescape(self.current_question.text) # html.unescape() is used to convert HTML entities to their corresponding characters, so that the question text is displayed correctly.
        return f"Q.{self.question_number}: {q_text}" # outputs the question number and the question text for the UI
        #user_answer = input(f"Q.{self.question_number}: {q_text} (True/False): ")
        #self.check_answer(user_answer)

    def check_answer(self, user_answer):
        correct_answer = self.current_question.answer
        if user_answer.lower() == correct_answer.lower():
            self.score += 1
            print("You got it right!")
        else:
            print("That's wrong.")

        print(f"Your current score is: {self.score}/{self.question_number}")
        print("\n")
