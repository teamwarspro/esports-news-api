# Python 3 — run on your server.
# TEAMWARS_KEY = your free key from https://teamwars.pro/api/docs/news
import os
import requests

r = requests.get(
    "https://teamwars.pro/api/v1/free/news",
    params={"lang": "en", "limit": 10},
    headers={"Authorization": "Bearer " + os.environ["TEAMWARS_KEY"]},
    timeout=10,
)
r.raise_for_status()
body = r.json()
for story in body["data"]:
    print(story["published_at"], story["title"], story["source_url"])
# Next page: params["cursor"] = body["meta"]["next_cursor"]
