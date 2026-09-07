# Latest Stable Release

# General Imports
import os

session_id = os.environ["SCRATCH_SESSION_ID"]
sa_username = os.environ["SCRATCH_USERNAME"]
project_id = os.environ["PROJECT_ID"]

# ScratchAttach
import scratchattach as sa
session = sa.login_by_id(session_id=session_id, username=sa_username)
# SCratch Client
scratch_cloud = session.connect_cloud(project_id) ## Project ID of Test project
scratch_client = scratch_cloud.requests()
#TuroboWarp Client
turbowarp_cloud = session.connect_tw_cloud(project_id) ## Project ID of Test project
turbowarp_client = turbowarp_cloud.requests()



@scratch_client.request
def ping():
    print("Pinged request recieved successfully!")
    return "pong from backend"

@turbowarp_client.request
def ping():
    print("Pinged request recieved successfully!")
    return "pong from backend"

@scratch_client.request
def weather_temp(city):
    print("Weather request recieved successfully!")
    print("Fetching weather for " + city)
    weather = get_weather(city)
    print("Successfully fetched weather for " + city )
    return weather["temp"]

@turbowarp_client.request
def weather_temp(city):
    print("Weather request recieved successfully!")
    print("Fetching weather for " + city)
    weather = get_weather(city)
    print("Successfully fetched weather for " + city )
    return weather["temp"]

@scratch_client.event
def on_ready():
    print("Backend handler is ready to receive requests!")

@turbowarp_client.event
def on_ready():
    print("Backend handler is ready to receive requests!")

scratch_client.start(thread=True) # thread=True is an optional argument. It makes the cloud requests handler run in a thread
turbowarp_client.start(thread=True) # thread=True is an optional argument. It makes the cloud requests handler run in a thread

#WeatherAPI
from apis.weather import get_weather
#WikipediaAPI
from apis.wiki import get_wiki

## city = "User Input from scratchattach" dictionary with keys: address, temp, precip
##weather = get_weather(city)

## page = "User Input from scratchattach"  get_wiki(page, 3) returns a summary of the Wikipedia page for the given topic, with a maximum of 3 sentences. If the page is flagged due to disallowed categories, it returns "Flagged". If no page is found, it returns None.
"""
wiki_summary = get_wiki(page, 3)
if wiki_summary is None:
    print("No Wikipedia page found for the topic: " + page)
elif wiki_summary == "Flagged":
    print("The Wikipedia page for the topic: '" + page + "' is flagged due to disallowed categories.")
else:
    print(wiki_summary)
"""
