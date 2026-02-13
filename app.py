# Isso é um comentário em python

# Essa linha importa o Flask
from flask import Flask

# Cria a aplicação Flask
app = Flask(__name__)

# Define a rota para página inicial
@app.route("/")
def hello_world():
    # Retorna uma resposta HTML simples
    return "<p>Hello, World!</p>"

@app.route("/meunome")
def meu_nome():
    return "<h1>Me chame de:<h1><p>Lucas</p>"

# Faz a aplicação rodar - ÚLTIMA COISA
if __name__ == "__main__":
    # Inicia o servidor Flask
    app.run(debug=True)