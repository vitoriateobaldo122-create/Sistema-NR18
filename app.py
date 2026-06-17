from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/checklist")
def checklist():

    obra = request.args.get("obra")
    responsavel = request.args.get("responsavel")
    data = request.args.get("data")

    return render_template(
        "checklist.html",
        obra=obra,
        responsavel=responsavel,
        data=data
    )

@app.route("/resultado", methods=["POST"])
def resultado():

    obra = request.form.get("obra")
    responsavel = request.form.get("responsavel")
    data = request.form.get("data")

    respostas = request.form.to_dict()

    conformes = 0
    nao_conformes = 0
    nao_aplicaveis = 0

    itens_conformes = []
    itens_nao_conformes = []
    itens_nao_aplicaveis = []

    for item, valor in respostas.items():

        if item in ["obra", "responsavel", "data"]:
            continue

        nome_item = item.replace("_", " ").title()

        if valor == "conforme":
                conformes += 1
                itens_conformes.append(nome_item)

        elif valor == "nao_conforme":
                nao_conformes += 1
                itens_nao_conformes.append(nome_item)

        elif valor == "nao_aplicavel":
                nao_aplicaveis += 1
                itens_nao_aplicaveis.append(nome_item)

    total_avaliado = conformes + nao_conformes

    if total_avaliado > 0:
        percentual = (conformes / total_avaliado) * 100
    else:
        percentual = 0
        
    if percentual >= 90:
        situacao = "Excelente"

    elif percentual >= 70:
        situacao = "Atenção"

    else:
        situacao = "Crítica"

    return render_template(
    "resultado.html",
    obra=obra,
    responsavel=responsavel,
    data=data,
    conformes=conformes,
    nao_conformes=nao_conformes,
    nao_aplicaveis=nao_aplicaveis,
    percentual=round(percentual, 1),
    situacao=situacao,
    itens_conformes=itens_conformes,
    itens_nao_conformes=itens_nao_conformes,
    itens_nao_aplicaveis=itens_nao_aplicaveis
)

if __name__ == "__main__":
    app.run(debug=True)