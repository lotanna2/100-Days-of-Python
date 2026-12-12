# import smtplib

# my_email = "lotaonye3@gmail.com"
# password = "qvgo zkeb tozi nqth"

# with smtplib.SMTP("smtp.gmail.com", 587) as connection: # creating the connection to the SMTP server
#     connection.starttls() # Secure the connection with TLS
#     connection.login(user=my_email, password=password)
#     connection.sendmail(from_addr=my_email, to_addrs="emekadavid179@gmail.com", msg="Subject:Hello\n\nThis is a test email.")

import datetime as dt

now = dt.datetime.now() # you tap into the datetime module and then the class datetime to get the current date and time
year = now.year

month = now.month
day_of_week = now.weekday()
print(day_of_week)

date_of_birth = dt.datetime(year=2001, month=10, day=22) # an object that stores my date of birth
age = year - date_of_birth.year
print(age)