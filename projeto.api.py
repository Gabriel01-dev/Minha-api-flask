from flask import Flask, request, jsonify

app = Flask(__name__)

usuarios = []

@app.route('/')
def home():
    return """
<html>
    <head>
        <title>API do Gabriel</title>
    </head>
    <body style="background-color:#111; color:white; text-align:center; font-family:Arial;">
        <h1>🚀 API do Gabriel</h1>
        <p>Se você tá vendo isso, funcionou 😎</p>
    </body>
</html>
"""
    
@app.route('/usuarios',methods=['POST'])
def criar_usuario():
    data = request.get_json()
    usuarios.append(data)
    return jsonify({"mensagem": "Usuário criado!"})

@app.route('/usuarios', methods=['GET'])
def listar_usuarios():
    return jsonify(usuarios)

@app.route('/usuarios/<int:index>', methods=['DELETE'])
def deletar_usuario(index):
    if index < len(usuarios):
        usuarios.pop(index)
        return jsonify({"mensagem": "Usuário deletado"})
    return jsonify({"erro": "Usuário nao encontrado"})

if __name__ == '__main__':
    app.run(debug=True)