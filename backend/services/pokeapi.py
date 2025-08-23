import requests
import random

POKEAPI_URL = "https://pokeapi.co/api/v2/pokemon/"

def get_random_pokemon():
    """Retorna dados de um Pokémon aleatório da PokéAPI"""
    pokemon_id = random.randint(1, 151)  # 1ª geração
    response = requests.get(f"{POKEAPI_URL}{pokemon_id}")
    
    if response.status_code != 200:
        return {"error": "Erro ao buscar Pokémon"}
    
    data = response.json()
    
    return {
        "id": data["id"],
        "name": data["name"],
        "sprite": data["sprites"]["front_default"],
        "types": [t["type"]["name"] for t in data["types"]],
        "stats": {s["stat"]["name"]: s["base_stat"] for s in data["stats"]}
    }
