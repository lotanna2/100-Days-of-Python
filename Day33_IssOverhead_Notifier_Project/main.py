import requests
from datetime import datetime
import smtplib
import time # generally used to add delays in the code

MY_EMAIL = "Lotaonye3@gmail.com"
MY_PASSWORD = "qvgo zkeb tozi nqth"
MY_LAT = 9.011248 # Your latitude
MY_LONG = 7.507273 # Your longitude


def is_iss_overhead(): # this checks if the ISS is overhead

    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    #Your position is within +5 or -5 degrees of the ISS position.
    if MY_LAT - 5 <= iss_latitude <= MY_LAT + 5 and MY_LONG - 5 <= iss_longitude <= MY_LONG + 5: 
        return True
    else:
        return False


def is_night(): # this checks if it is currently dark

    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.now()

    if time_now.hour >= sunset or time_now.hour <= sunrise: # this checks if the current time is after sunset or before sunrise
        return True
    else:
        return False

while True:
    time.sleep(60)  # Check every 60 seconds
    if is_iss_overhead() and is_night(): # this checks if the ISS is overhead and it is currently dark
        connection = smtplib.SMTP("smtp.gmail.com")  # send email to tell me to look up
        connection.starttls()
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=MY_EMAIL,
            msg="Subject: Look Up!\n\nThe ISS is above you in the sky!"
        )
        connection.quit()

#If the ISS is close to my current position
# and it is currently dark
# Then send me an email to tell me to look up.
# BONUS: run the code every 60 seconds.



