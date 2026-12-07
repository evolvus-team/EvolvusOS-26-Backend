# Latest Stable Release

# General Imports
import os
import hashlib
import base64

# Cross-File Functions
#WeatherAPI
from apis.weather import get_weather
#WikipediaAPI
from apis.wiki import get_wiki
# PFP-Loader
from apis.pfp import getPfp as fetch_pfp
# Database/Cloud Account Management
from accounts.accounts import create_account, get_account, compare_hashes, check_username, set_verified, get_save
verification_attempts = {} # Dictionary to store verification attempts for each username
from accounts.database import initialize_database
initialize_database()

# Environment Variables
session_id = os.environ["SCRATCH_SESSION_ID"]
sa_username = os.environ["SCRATCH_USERNAME"]
main_project_id = os.environ["PROJECT_ID"]
auth_project_id = os.environ["AUTH_PROJECT_ID"]

# ScratchAttach
import scratchattach as sa
session = sa.login_by_id(session_id=session_id, username=sa_username)
# Scratch Client
scratch_cloud = session.connect_cloud(main_project_id) ## Project ID of Test project
scratch_client = scratch_cloud.requests()
#TurboWarp Client
turbowarp_cloud = session.connect_tw_cloud(main_project_id) ## Project ID of Test project
turbowarp_client = turbowarp_cloud.requests()


## Ping/Pong Requests
@scratch_client.request
def ping():
    print("Pinged request recieved successfully!")
    return "pong from backend"

@turbowarp_client.request
def ping():
    print("Pinged request recieved successfully!")
    return "pong from backend"


## Weather Requests
@scratch_client.request
def fetch_weather(city):
    print("Weather request recieved successfully!")
    print("Fetching weather for " + city)
    weather = get_weather(city)
    print("Successfully fetched weather for " + city )
    return weather

@turbowarp_client.request
def fetch_weather(city):
    print("Weather request recieved successfully!")
    print("Fetching weather for " + city)
    weather = get_weather(city)
    print("Successfully fetched weather for " + city )
    return weather


## PFP Requests
@scratch_client.request
def getPfp(user, qual):
    print("PFP Request recieved successfully!")
    print("Fetching pfp for " + user + " with quality " + qual)
    pfp = fetch_pfp(user, qual)
    print("Successfully fetched pfp for " + user + " with quality " + qual)
    return pfp

@turbowarp_client.request
def getPfp(user, qual):
    print("PFP Request recieved successfully!")
    print("Fetching pfp for " + user + " with quality " + qual)
    pfp = fetch_pfp(user, qual)
    return pfp


## Cloud Accounts
@scratch_client.request
def make_account(username, password_hash, save):
    print("Account creation request recieved successfully!")
    if check_username(username):
        print("Username already exists: " + username)
        return False
    else:
        success = create_account(username, password_hash, save)
        if success  == True:
            print("Account created successfully for username: " + username)
            return True
        else:
            print("Account creation failed for username: " + username)
            return False

@turbowarp_client.request
def make_account(username, password_hash, save):
    print("Account creation request recieved successfully!")
    if check_username(username):
        print("Username already exists: " + username)
        return False
    else:
        success = create_account(username, password_hash, save)
        if success:
            print("Account created successfully for username: " + username)
            return True
        else:
            print("Account creation failed for username: " + username)
            return False

@scratch_client.request
def get_savecode(username):
    print("Save code request recieved successfully!")
    return get_save(username)
        

@turbowarp_client.request
def get_savecode(username):
    print("Save code request recieved successfully!")
    return get_save(username)


@scratch_client.request
def verify_password(username, scratch_hash):
    print("Password verification request recieved successfully!")
    if username is None or scratch_hash is None:
        print("Username or scratch_hash is Blank or Missing. Username: " + str(username) + ", scratch_hash: " + str(scratch_hash))
        return "Error: Username or scratch_hash is Blank or Missing"
    if not check_username(username):
        print("Username does not exist: " + username)
        return "Error: Username does not exist"
    else:
        is_valid = compare_hashes(username, scratch_hash)
        if is_valid:
            print("Password verified successfully for username: " + username)
            return True
        else:
            print("Password verification failed for username: " + username)
            return False

@turbowarp_client.request
def verify_password(username, scratch_hash):
    print("Password verification request recieved successfully!")
    if username is None or scratch_hash is None:
        print("Username or scratch_hash is Blank or Missing. Username: " + str(username) + ", scratch_hash: " + str(scratch_hash))
        return False
    if not check_username(username):
        print("Username does not exist: " + username)
        return False
    else:
        is_valid = compare_hashes(username, scratch_hash)
        if is_valid:
            print("Password verified successfully for username: " + username)
            return True
        else:
            print("Password verification failed for username: " + username)
            return False

@scratch_client.request
def verify_user(username):
    try:
        user = session.connect_user(username)

        verificator = user.verify_identity(
            verification_project_id=auth_project_id,
            verification_code_length=6,
        )

        verification_attempts[username] = verificator

        return f"{verificator.projecturl}|{verificator.code}"

    except Exception as e:
        print(f"Verification error: {e}")
        return "verification_error"


@scratch_client.request
def check_verification(username):
    try:
        account = get_account(username)

        if account is None:
            return "account_not_found"

        # Already verified, so don't run ScratchAttach verification
        if account["verified"] == 1:
            return "verified"

        verificator = verification_attempts.get(username)

        if verificator is None:
            return "no_verification"

        if verificator.check():
            set_verified(username)

            del verification_attempts[username]

            return "verified"

        return "not_verified"

    except Exception as e:
        print(f"Verification check error: {e}")
        return "verification_error"

@turbowarp_client.request
def verify_user(username):
    try:
        user = session.connect_user(username)

        verificator = user.verify_identity(
            verification_project_id=auth_project_id,
            verification_code_length=6,
        )

        verification_attempts[username] = verificator

        return f"{verificator.projecturl}|{verificator.code}"

    except Exception as e:
        print(f"Verification error: {e}")
        return "verification_error"


@turbowarp_client.request
def check_verification(username):
    try:
        account = get_account(username)

        if account is None:
            return "account_not_found"

        # Already verified, so don't run ScratchAttach verification
        if account["verified"] == 1:
            return "verified"

        verificator = verification_attempts.get(username)

        if verificator is None:
            return "no_verification"

        if verificator.check():
            set_verified(username)

            del verification_attempts[username]

            return "verified"

        return "not_verified"

    except Exception as e:
        print(f"Verification check error: {e}")
        return "verification_error"

@scratch_client.request
def fetch_wiki_summary(page, length):
    print("Wiki summary request received successfully!")
    print(f"Sent by: {generate_user_id(scratch_client.get_requester())}")
    summary = get_wiki(page, sentences=length)
    print("Successfully fetched wiki summary for " + page)
    return summary

@turbowarp_client.request
def fetch_wiki_summary(page, length):
    print("Wiki summary request received successfully!")
    print(f"Sent by: {generate_user_id(turbowarp_client.get_requester())}")
    summary = get_wiki(page, sentences=length)
    print("Successfully fetched wiki summary for " + page)
    return summary

def generate_user_id(user):
    if user is None:
        return "Unknown"

    return hashlib.sha256(user.encode("utf-8")).hexdigest()[:12]

## Backend Start
@scratch_client.event
def on_ready():
    print("Backend handler is ready to receive requests!")

@turbowarp_client.event
def on_ready():
    print("Backend handler is ready to receive requests!")

scratch_client.start(thread=True) # thread=True is an optional argument. It makes the cloud requests handler run in a thread
turbowarp_client.start(thread=True) # thread=True is an optional argument. It makes the cloud requests handler run in a thread


## city = "User Input from scratchattach" dictionary with keys: address, temp, precip
##weather = get_weather(city)

