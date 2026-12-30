import requests

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"

## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

## STEP 2: Use https://newsapi.org
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 

## STEP 3: Use https://www.twilio.com
# Send a seperate message with the percentage change and each article's title and description to your phone number. 


#Optional: Format the SMS message like this: 
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

api_key = "MHC8SUHTQFV2K1Q3" # Replace with your actual Alpha Vantage API key
alpha_vantage_endpoint = "https://www.alphavantage.co/query"

stock_params = {

    "function": "TIME_SERIES_DAILY", # this is the function from the API documentation that retrieves daily stock prices
    "symbol": STOCK,
    "apikey": api_key
}

response = requests.get(alpha_vantage_endpoint, params=stock_params)
data = response.json()
stock_data = data["Time Series (Daily)"]

stock_date = list(stock_data.keys()) # Gets all the dates from the stock data and puts them in a list

yesterday = stock_date[0] # Gets the most recent date (yesterday)
day_before_yesterday = stock_date[1] # Gets the date before yesterday

yesterday_closing_price = float(stock_data[yesterday]["4. close"]) # Gets the closing price for yesterday, float converts strings to a number
day_before_yesterday_closing_price = float(stock_data[day_before_yesterday]["4. close"]) # Gets the closing price for the day before yesterday, float converts strings to a number

percentage_change = ((yesterday_closing_price - day_before_yesterday_closing_price) / day_before_yesterday_closing_price) * 100 # Clculates the percentage change 

if abs(percentage_change) >= 5: # checks if the percentage change is greater than or equal to 5% (abs() that returns a positive number regardless of whether the result is negative or positive.)
    print("Get News")


# news api key

news_api_key = "082a614c368c44aea7c103c7879ad948"  # Replace with your actual News API key
news_endpoint = "https://newsapi.org/v2/everything"

news_params = {
    "q": '"Tesla Inc" OR Tesla',
    "apikey": news_api_key,
    "pagesize": 3, # Get the first 3 news articles
    "language": "en", # Get news articles in English
    "sortBy": "publishedAt"  # Sort articles by most recent
}

response = requests.get(news_endpoint, params=news_params)
news_data = response.json() # Print the news data to see the structure of the response 

articles = news_data["articles"] 