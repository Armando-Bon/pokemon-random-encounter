import os
from dotenv import load_dotenv
import google.generativeai as genai
import requests


load_dotenv()

API_KEY = os.getenv("API_KEY")

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')

IMAGE_API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/imagen-4.0-generate-001:predict?key={API_KEY}"


def narrador(pokemon_nome: str):

    prompt = (
        f'Você é um narrador de RPG com um estilo de escrita vívido e direto. '
        f'O jogador está explorando uma área selvagem e acaba de encontrar um {pokemon_nome}. '
        f'Descreva o cenário e o aparecimento do Pokémon em 2 ou 3 frases curtas. '
        f'Crie uma atmosfera de surpresa e expectativa.'
    )

    try:
        response = model.generate_content(prompt)
        return response.text
    
    except Exception as e:
        print(f"Erro ao chamar a API do Gemini: {e}")
        return f"Você encontrou um {pokemon_nome} selvagem, mas a emoção do momento o deixou sem palavras!"
     

def gerar_imagem_encontro(pokemon_nome: str, narrativa: str):

    prompt_para_imagem = (
        f"Digital art in a vibrant anime style of a Pokémon encounter. "
        f"The scene is based on this description: '{narrativa}'. "
        f"The main focus is the wild Pokémon, a {pokemon_nome}. "
        f"The style should be epic and atmospheric. No text, no watermarks."
    )
    # O payload (dados) para a API de imagem
    payload = {
        "instances": [{"prompt": prompt_para_imagem}],
        "parameters": {"sampleCount": 1}
    }

    try:
        # Faz a requisição POST para a API
        response = requests.post(IMAGE_API_URL, json=payload)
        response.raise_for_status()  # Lança um erro se a resposta não for 200 OK
        
        result = response.json()

        # Extrai os dados da imagem, que vêm em formato base64
        if "predictions" in result and len(result["predictions"]) > 0:
            image_data = result["predictions"][0].get("bytesBase64Encoded")
            return image_data
        else:
            print("Resposta da API de imagem não continha predições.")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Erro ao chamar a API do Imagen: {e}")
        if e.response:
            print(f"Detalhes do erro: {e.response.text}") 
        return None