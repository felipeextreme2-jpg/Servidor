from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/receber-dados', methods=['POST'])
def receber_dados():
    dados = request.get_json(force=True)
    print(dados)

    return jsonify({
        "status": "ok"
    }), 200
