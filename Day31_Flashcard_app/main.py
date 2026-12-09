from tkinter import *
import pandas as pd
import random

BACKGROUND_COLOR = "#B1DDC6"

# Create the application window 

window = Tk()

window.title("Flashcard App")
window.config(bg=BACKGROUND_COLOR, padx=50, pady=50)

card_front_img = PhotoImage(file= "images/card_front.png")
card_back_img = PhotoImage(file="images/card_back.png")
wrong_img = PhotoImage(file="images/wrong.png")
right_img = PhotoImage(file="images/right.png")

canvas = Canvas( # Create a canvas to display the flashcard image
    width=card_front_img.width(), # Set the canvas width to match the card front image
    height=card_front_img.height(), # Set the canvas height to match the card front image
    bg=BACKGROUND_COLOR,
    highlightthickness=0 # Remove the border around the canvas
)

card_background = canvas.create_image( # displays the image on the canvas
    card_front_img.width() / 2, # Set the x-coordinate to the center of the canvas by 
    card_front_img.height() / 2 # Set the y-coordinate to the center of the canvas
    ,image=card_front_img # Set the image to display on the canvas
)

# Load the data from the CSV file into a pandas DataFrame in the application window
try: 
    data = pd.read_csv("data/french_words_to_learn.csv")
except (FileNotFoundError, pd.errors.EmptyDataError):
    data = pd.read_csv("data/french_words.csv")
    
dic_to_learn = data.to_dict(orient="records") # orient="records" converts the DataFrame to a list of dictionaries, each representing a row in the CSV file


# Function to display the next flashcard on the canvas

def next_card():
    global current_card, flip_timer # Declare current_card and flip_timer as global variables that can be used throughout the program

    if flip_timer: # If a flip timer is already set, cancel it to prevent multiple flips
        window.after_cancel(flip_timer)

    if len(dic_to_learn) == 0: # this function tells python if there are no words left, and displays a message accordingly and stops the function so it doesnt try to select a random word
        canvas.itemconfig(card_title, text="Finished", font=("Arial", 40, "bold"))
        canvas.itemconfig(card_word, text="You've learned all the words!", font=("Arial", 25, "bold"))
        return

    current_card = random.choice(dic_to_learn) # Select a random flashcard from the list of dictionaries

    canvas.itemconfig(card_background, image=card_front_img)
    canvas.itemconfig(card_title, text="French", fill="black")
    canvas.itemconfig(card_word, text=current_card["French"], fill="black")

    flip_timer = window.after(3000, flip_card) # Automatically flip the card after 3 seconds    


# Function to handle when the user knows the current flashcard

def is_known():
    dic_to_learn.remove(current_card) # Remove the current card from the list of cards to learn
    save_progress() # Save the updated list of cards to learn to the CSV file
    next_card() # Display the next flashcard on the canvas



# saves the updated list of cards to learn to a CSV file

def save_progress():
    data_to_learn = pd.DataFrame(dic_to_learn) # Convert the list of dictionaries to a DataFrame
    data_to_learn.to_csv("data/french_words_to_learn.csv", index=False) # Save the DataFrame to a CSV file without the index column

current_card = random.choice(dic_to_learn) # Select a random flashcard from the list of dictionaries
flip_timer = None # Initialize the flip timer as None meaning no card flip is scheduled yet



# Create the initial flashcard on the canvas

card_title = canvas.create_text(
    400, 150, # Set the x and y coordinates for the text on the canvas
    text="French", # displays the language title on the canvas
    font=("Arial", 40, "bold") # Set the font for the text on the canvas
)

card_word = canvas.create_text( # asigned the text object to a variable so it can be updated later
    400, 250, # Set the x and y coordinates for the text on the canvas
    text=current_card["French"], # displays the French word from the current flashcard
    font=("Arial", 60, "bold") # Set the font for the text on the canvas
)

canvas.grid(row=0, column=0, columnspan=2) # Place the canvas in the window using grid layout


# create the wrong and right answer buttons

wrong_button = Button( # create a button for the wrong answer
    image=wrong_img,
    highlightthickness=0,
    command=next_card
)

wrong_button.grid(row=1, column=0) # Place the wrong button in the window using grid layout

right_button = Button( # create a button for the right answer
    image=right_img,
     highlightthickness=0,
     command=is_known
)

right_button.grid(row=1, column=1) # Place the right button in the window using grid layout


# Creating the flip functionality for the flashcards

def flip_card():
    canvas.itemconfig(card_background, image=card_back_img) # changes the background image to the back of the card
    canvas.itemconfig(card_word, text=current_card["English"], fill="white")
    canvas.itemconfig(card_title, text="English", fill="white")
    
next_card() # Display the initial flashcard on the canvas before starting the main loop
window.mainloop()
