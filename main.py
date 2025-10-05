import requests
import os

def cls():
    os.system("cls")

class Moves():
    def __init__(self, name):
        request = requests.get(f"https://pokeapi.co/api/v2/move/{name}")

        if request.status_code == 200:
            data = request.json()
        else:
            raise Exception(f"The move {name} doesn't exist")
        
        self.name = name

        self.power = data["power"]

        self.pp = data["pp"]

        self.accuracy = data["accuracy"]

        self.type = data["type"]["name"]

    def __str__(self):
        pass


class Pokemon():
    def __init__(self, name, level):
        request = requests.get(f"https://pokeapi.co/api/v2/pokemon/{name}")

        if request.status_code == 200:
            data = request.json()
        else:
            raise Exception(f"The pokemon {name} doesn't exist")
        
        if level < 0 or level > 100:
            raise Exception("The level needs to be between 0 and 100")
        
        self.name = data["name"]

        self.life = data["stats"][0]["base_stat"]

        self.attack = data["stats"][1]["base_stat"]

        self.defense = data["stats"][2]["base_stat"]

        self.speed = data["stats"][5]["base_stat"]

        self.types = []

        for element in data["types"]:
            self.types.append(element["type"]["name"])

        self.moves = []

    def learnMove(self, move: Moves):
        if len(self.moves) <= 4:
            if move.type in self.types:
                self.moves.append(move)
                print(f"{self.name} learned move {move.name}")
            else:
                raise Exception(
                    f"Pokemon of type {self.types[0]} can't learn move of type {move.type}"
                )
        else:
            raise Exception(
                f"{self.name} can't learn more moves"
            )

    def __str__(self):
        return f"""
Name: {self.name}
    Hp: {self.life}
    Attack: {self.attack}
    Deffense: {self.defense}
    Speed: {self.speed}
    Type: {self.types}
"""
cls()

pika = Pokemon("pikachu", 10)

print(pika)

pika.learnMove(Moves("thunder"))