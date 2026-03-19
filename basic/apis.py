import requests
import json
import datetime

"""api_url = "http://api.open-notify.org/astros.json"

rez = requests.get(api_url)
print(rez.status_code)
rez_dict = json.loads(rez.text)
#print(rez_dict)
#print(type(rez_dict))
print(rez_dict["people"][0])"""


import requests
import json
import datetime


api_url = "https://6e41-77-28-137-47.ngrok-free.app"

izbor = int(input("Vnesete 1 za da gi vidite site zapisi, 2 za da dodadete nov zapis: "))
if izbor == 1:
#GET
    rez = requests.get(f"{api_url}/items") # https://6e41-77-28-137-47.ngrok-free.app/items
    res_dict = json.loads(rez.text)
    for todo in res_dict:
        print(f"Name: {todo['name']}, Status: {todo['status']}")

elif izbor == 2:
    nov_todo = {}
    nov_todo["name"] = input("Vnesete go imeto na todo: ")
    nov_todo["datetime"] = str(datetime.datetime.now())
    nov_todo["description"] = input("Vnesete opis: ")
    nov_todo["status"] = "TODO"

    rez = requests.post(f"{api_url}/items", json=nov_todo)
    print(rez.status_code)
    print(rez.text)


