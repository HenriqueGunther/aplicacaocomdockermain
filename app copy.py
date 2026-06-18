from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Smart Parking</h1>
    <p>Acesse /vagas?ocupadas=5</p>
    """

# A rota recebe um parâmetro pela URL e calcula as vagas livres.
# Foi utilizada uma constante para facilitar futuras alterações sem modificar a lógica da aplicação.

@app.route("/vagas")
def vagas():
    total_vagas = 20

    ocupadas = int(request.args.get("ocupadas", 0))
    livres = total_vagas - ocupadas

    return {
        "total_vagas": total_vagas,
        "ocupadas": ocupadas,
        "livres": livres
    }

if __name__ == "__main__":
    # O host 0.0.0.0 permite que a aplicação seja acessada fora do container Docker.
    
    app.run(host="0.0.0.0", port=5000)