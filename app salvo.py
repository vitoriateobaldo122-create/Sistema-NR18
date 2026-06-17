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

    print("OBRA:", obra)
    print("RESPONSAVEL:", responsavel)
    print("DATA:", data)

    return render_template(
        "checklist.html",
        obra=obra,
        responsavel=responsavel,
        data=data
    )

@app.route("/resultado", methods=["POST"])
def resultado():

    resposta = request.form.get("guarda_corpo")

    return f"Resposta escolhida: {resposta}"

if __name__ == "__main__":
    app.run(debug=True)