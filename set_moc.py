from decouple import config
import requests
import json
import time

with open("mocdata.json", "r", encoding="utf-8") as file:
    data = json.loads(file.read())
    for item in data:
        res = requests.post(
            config("MY_URL") + "/api/post/",
            headers={"Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzk4MDI5MDMzLCJpYXQiOjE3OTgwMTEwMzMsImp0aSI6IjgwNjYzOTA0MDU2YzRhZGQ4OTY1YTMxZjFhNTFjNTNjIiwidXNlcl9pZCI6IjIifQ.fik3U0ZE7IF49_s6wN36N9SBE1ROGP0fockq8J1Z3T8"},
            json=item
        )
        print(res)
        time.sleep(.5)