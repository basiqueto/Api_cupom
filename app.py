from datetime import datetime


from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def principal():
    dados = {
        "msg": "API está online📶📡",
        "status":"success",
    }
    return jsonify(dados), 200


@app.route('/cupom_desconto', methods=['POST'])
def cupom_desconto():
    try:
        dados_entrada = request.get_json()
        print(f"Entrada: {dados_entrada}")
        valor_original = float(dados_entrada["valor_original"])
        cupom_primeira = dados_entrada["cupom_primeira"]

        if valor_original <= 100:
            desconto = 0
        elif valor_original > 500:
            desconto = valor_original * (10/100)
        else:
            desconto = valor_original * (5/100)

        if cupom_primeira == "TRUE" and (valor_original > 50):
            desconto = desconto + 25
        valor_final = valor_original - desconto

        data_verificacao = datetime.today().isoformat()


        dados = {
            "data_processamento":data_verificacao,
            "valor_original":valor_original,
            "valor_desconto":desconto,
            "valor_final":valor_final
        }

        return jsonify(dados), 200
    except Exception as e:
        return jsonify({"msg":str(e)}), 500






if __name__ == '__main__':
    app.run(debug=True, port=5002, host='0.0.0.0')