import requests


api_key = "6eab5c6c51cb4cf799e961f6def6b73a"
owm_endpoint = "https://api.openweathermap.org/data/2.5/weather"

weather_params = {
    "lat": 9.005395,
    "lon": 7.515792,
    "appid": api_key,
}

response = requests.get(owm_endpoint, params=weather_params)

#print(response.status_code) # status_code is added to check if the request was successful and output the status code of the response. A status code of 200 indicates success, while other codes indicate various errors or issues with the request.

print(response.json()) # json() method is used to parse the response content as JSON and output the weather data in a structured format.