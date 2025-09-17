import requests,io,os
from PIL import Image
class Gary:
    def random():
        gary = requests.get("https://api.garythe.cat/gary")
        return gary.json()["number"]
    def get(number):
        gary = requests.get(f"https://api.garythe.cat/Gary/Gary{number}.jpg")
        content = gary.content
        return io.BytesIO(content)
    def quote():
        gary = requests.get("https://api.garythe.cat/quote")
        return gary.json()["quote"]
class Goober:
    def random():
        goob = requests.get("https://api.garythe.cat/goober")
        return goob.json()["number"]
    def get(number):
        gary = requests.get(f"https://api.garythe.cat/Goober/Goober{number}.jpg")
        content = gary.content
        return io.BytesIO(content)
# :3