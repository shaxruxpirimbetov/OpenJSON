from decouple import config
import requests

url = config("MY_URL")
res = requests.get(url + "/api/user/")
print(res.json())