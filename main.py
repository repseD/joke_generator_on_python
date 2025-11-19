from fastapi import FastAPI
import requests

app = FastAPI()

class Joka():
    def __init__(self, id:int, setup:str, punchline:str):
        self.id = id
        self.setup = setup
        self.punchline = punchline
    def print_joke(self):
        print(f"{self.id}: {self.setup} - {self.punchline}")


@app.get("/joke")
def get_joke():
    response = requests.get("https://official-joke-api.appspot.com/random_joke")
    data = response.json()
    j = Joka(data["id"], data["setup"], data["punchline"])
    j.print_joke()
    if response.status_code == 200:
        return response.json()
    return {"error": "Не удалось получить шутку"}


