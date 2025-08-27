from flask import Blueprint, jsonify
from services.pokeapi import get_random_pokemon
from services.gemini_service import narrador, gerar_imagem_encontro

encontro_bp = Blueprint('encontro', __name__, url_prefix='/api')

# Define a rota. Como já temos o prefixo /api, esta rota será /api/encontro.
@encontro_bp.route("/encontro")
def handle_encontro():
    pokemon_data = get_random_pokemon()

    if not pokemon_data or 'name' not in pokemon_data:
        return jsonify({"error": "Não foi possível obter dados do Pokémon."}), 500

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
