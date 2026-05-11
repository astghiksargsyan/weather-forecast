import requests
import json
import argparse

#simplest example
"""response = requests.get("http://api.openweathermap.org/geo/1.0/direct?q=London&limit=5&appid=a9dcd4b2b80bb1fefaef1a7f2d309caf")
data = json.loads(response.text)
print(data)"""

parser = argparse.ArgumentParser()
parser.add_argument('-c', "--city",  help='Enter a  name of the city', required=True)   
parser.add_argument('-t',  '--temperature',  help = 'Show only Temperature')    
parser.add_argument('-f', '--feels-like', help = 'Show only Feels Like')   
parser.add_argument('-hu', '--humidity',  help = 'Shows only Humidity') 
parser.add_argument('-p', '--pressure',  help = 'Shows only Pressure')   
parser.add_argument('-w', '--wind_speed',  help = 'Shows only Wind Speed')  
parser.add_argument('-d', '--description', help = 'Shows only Description')    
args = parser.parse_args()

#response = requests.get(f"http://api.openweathermap.org/geo/1.0/direct?q={args.city}&limit=5&appid=a9dcd4b2b80bb1fefaef1a7f2d309caf")
def connect_API():
    api_key = "a9dcd4b2b80bb1fefaef1a7f2d309caf"
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    city_name = args.city
    complete_url = f"{base_url}?appid={api_key}&q={city_name}&units=metric"
    response = requests.get(complete_url)
    data = response.json()
    return data

#print separate values
def display_temperature(data):
    print(f"Temperature: {data['main']['temp']} °C")
def feels_like(data):
    print(f"Feels like : {data['main']['feels_like']} °C")
def humidity(data):
    print(f"Humidity: {data['main']['humidity']} %")
def pressure(data):
    print(f"Pressure: {data['main']['pressure']} hPa")
def wind_speed(data):
    print(f"Wind Speed: {data['wind']['speed']} m/s")
def description(data):
    for el in data['weather']:
        print(f"Description: {el['description'].title()}")
#print Full data
def display_full_data(data):
    print(f"Temperature: {data['main']['temp']} °C")#
    print(f"Feels Like: {data['main']['feels_like']} °C")#
    print(f"Humidity: {data['main']['humidity']} %")#
    print(f"Pressure: {data['main']['pressure']} hPa")#
    print(f"Wind Speed: {data['wind']['speed']} m/s")
    for el in data['weather']:
        print(f"Description: {el['description'].title()}")

def main():
    data = connect_API()
    print(f"City name: {data['name']}")
    print("-" *30)
    #print(data)
    if args.temperature:
        display_temperature(data)
    if args.feels_like:
        feels_like(data)
    if args.humidity:
        humidity(data)
    if args.pressure:
        pressure(data)
    if args.wind_speed:
        wind_speed(data)
    if args.description:
        description(data)
    if not args.temperature and not args.feels_like and not args.humidity and not args.pressure and not args.wind_speed and not args.description:
        display_full_data(data)
    
main()