# Line 1: Import the 'requests' tool we installed.
# This gives our script the ability to talk to websites.
import requests

# Line 2: Store the API's web address in a variable.
# This is the address of the "kitchen" we want to order from.
api_url = "http://api.open-notify.org/astros.json"

# Line 3: Send a request to the API and store the response.
print("Asking the API who is in space right now...")
response = requests.get(api_url)
data = response.json()
print("Got a response!")

# Line 4: Get the number of people and the list of people.
number_in_space = data["number"]
people_in_space = data["people"]

# Line 5: Print the results.
print("")
print(f"Right now, there are {number_in_space} people in space!")
print("")
print("--- Their names are: ---")
print("")
for person in people_in_space:
    print(f"  {person['name']}  (on the {person['craft']})")
    print("")
