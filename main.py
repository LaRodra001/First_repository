import requests
import os

class Pokemon():
    def __init__(self, name):
        request = requests.get(f"https://pokeapi.co/api/v2/pokemon/{name}")

        if request.status_code == 200:
            data = request.json()
        else:
            raise Exception(f"The pokemon {name} doesn't exist")
        
        self.name = data[name]

        self.life = data["stats"][0]["base_stat"]

        self.attack = data["stats"][1]["base_stat"]

        self.defense = data["stats"][2]["base_stat"]

        self.speed = data["stats"][5]["base_stat"]

    def __str__(self):
        return f"""
Name: {self.name}
    Hp: {self.life}
    Attack: {self.attack}
    Deffense: {self.defense}
    Speed: {self.speed}
"""

name = input("Pokemon name: ").lower()

def cls():
    os.system("cls")