# Your code goes here

import datetime as dt
import random
import smtplib

my_email = "lotaonye3@gmail.com"
password = "qvgo zkeb tozi nqth"

today = dt.datetime.now() # you tap into the datetime module and then the class datetime to get the current date and time, year etc
day_of_week = today.weekday() # returns anumer from 0-6 for mon - sunday

if day_of_week < 5: # Monday to Friday

    with open("quotes.txt", encoding="utf-8") as file:  #utf-8 encoding ensures proper handling of special characters in the quotes
        all_quotes = file.readlines() # reads all lines from the file and stores them in a list
    quote = random.choice(all_quotes) # selects a random quote from the list

    # Send the quote via email
    with smtplib.SMTP("smtp.gmail.com", 587) as connection: # connect to the Gmail SMTP server
        connection.starttls() # secure the connection
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs="emekadavid179@gmail.com",
            msg=f"Subject: Your Daily Motivation\n\n{quote}".encode("utf-8")  # converts the message to bytes using UTF-8 encoding
        )

    