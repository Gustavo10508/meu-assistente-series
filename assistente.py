import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

class AssistenteMaratonas:

    def buscar_serie(self, titulo):
        url = f"http://www.omdbapi.com/?t={titulo}&apikey={API_KEY}"

        try:
            resposta = requests.get(url)
            dados = resposta.json()

            if dados["Response"] == "False":
                return {"erro": "Serie não encontrada"}

            return {
                "titulo": dados["Title"],
                "ano": dados["Year"],
                "nota": dados["imdbRating"]
            }

        except:
            return {"erro": "Erro ao acessar API"}

    def listar_series(self):

        lista = [
            "Breaking Bad",
            "Naruto",
            "Round 6"
        ]

        resultados = []

        for serie in lista:
            resultado = self.buscar_serie(serie)
            resultados.append(resultado)

        return resultados