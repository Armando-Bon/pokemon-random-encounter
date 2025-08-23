from flask import Flask, jsonify
from services.pokeapi import get_random_pokemon
from services.gemini_service import narrador, gerar_imagem_encontro

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "API do Random Encounter esta rodando!"})

@app.route("/encontro")
def encontro():
    pokemon_data = get_random_pokemon()

    nome_pokemon = pokemon_data['name']
    narrativa_encontro = narrador(nome_pokemon)

    imagem_base64 = gerar_imagem_encontro(nome_pokemon, narrativa_encontro)
    imagem_url = None

    if imagem_base64:
        imagem_url = f"data:image/png;base64,{imagem_base64}"

    return jsonify({
        "pokemon": pokemon_data,
        "narrativa": narrativa_encontro,
        "imagem_url": imagem_url 
    })

if __name__ == "__main__":
    app.run(debug=True)
