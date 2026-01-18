from fastapi import FastAPI
from datetime import datetime
import requests
import os

app = FastAPI()

API_KEY = os.environ.get("API_KEY") 

@app.get("/memes/search")
def search_memes(keyword: str):
    url = "https://api.apileague.com/search-memes"
    params = {
        "api-key": API_KEY,
        "query": keyword
    }

    response = requests.get(url, params=params)
    
    data = response.json()

    meme = data["memes"][0]

    resultado = {
        "texto": meme["description"],
        "imagen": meme["url"],
        "total_disponibles": data["available"]
    }

    return resultado


@app.get("/memes/random")
def search_memes():
    url = "https://api.apileague.com/retrieve-random-meme"
    params = {
        "api-key": API_KEY,
    }

    response = requests.get(url, params=params)
    
    data = response.json()

    resultado = {
        "texto": data["description"],
        "imagen": data["url"],
        "fecha_consulta": datetime.now().isoformat()
    }

    return resultado