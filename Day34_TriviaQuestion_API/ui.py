from tkinter import *
from quiz_brain import QuizBrain # QuizBrain is the class imported from quiz_brain.py so that the UI can access the quiz data and functionality


THEME_COLOR = "#375362"


class QuizInterface: # this class is responsible for managing the user interface of the quiz application, including displaying questions, handling user input, and updating the score

    def __init__(self, quiz_brain: QuizBrain): # takes in an instance of the QuizBrain class as an argument
        self.quiz = quiz_brain # assigns the instance of the QuizBrain class to the variable self.quiz so it can be used at the bottom of the class

        self.window = Tk() # this creates a new Tkinter window and assigns it to the variable self.window
        self.window.title("Quizzler") # this sets the title of the window to "Quizzler" 
        self.window.config(padx=20, pady=20, bg=THEME_COLOR) # this sets the padding around the window and the background color to THEME_COLOR

        self.score_label = Label(text="Score: 0", fg="white", bg=THEME_COLOR) # this creates a new label widget that displays the score, with white text on a background of THEME_COLOR
        self.score_label.grid(row=0, column=1) # this places the score label

        self.canvas = Canvas(width=300, height=250, bg="white") # this creates a new canvas widget with a width of 300 pixels and a height of 250 pixels, with a white background
        self.question_text = self.canvas.create_text(
            150,
            125, 
            text="Some question text", 
            fill=THEME_COLOR, font=("Arial", 20, "italic"), width=280) # this creates a new text item on the canvas with the specified text, fill color, font, and width
        self.canvas.grid(row=1, column=0, columnspan=2, pady=50)

        true_image = PhotoImage(file="images/true.png") # this loads an image from the specified file and assigns it to the variable true_image
        self.true_button = Button(image=true_image, highlightthickness=0) # this creates a new button widget with the specified image and no highlight border
        self.true_button.grid(row=2, column=0) # this places the true button

        false_image = PhotoImage(file="images/false.png") # this loads an image from the specified file and assigns it to the variable false_image
        self.false_button = Button(image=false_image, highlightthickness=0) # this creates
        self.false_button.grid(row=2, column=1) # this places the false button

        self.get_next_question() # this calls the get_next_question() method to display the first question when the UI is initialized
        
        self.window.mainloop() # this starts the Tkinter event loop, which keeps the window open and responsive to user interactions

    def get_next_question(self):
        q_text = self.quiz.next_question() # this calls the next_question() method from the QuizBrain class and assigns the returned question text to the variable q_text
        self.canvas.itemconfig(self.question_text, text=q_text)