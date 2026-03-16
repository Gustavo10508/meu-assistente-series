from flask import Flask, jsonify
from assistente import AssistenteMaratonas

app = Flask(__name__)

@app.route("/")
def inicio():

    assistente = AssistenteMaratonas()
    dados = assistente.listar_series()

    return jsonify(dados)

if __name__ == "__main__":
    app.run(debug=True)