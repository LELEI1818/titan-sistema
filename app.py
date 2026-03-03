from flask import Flask, render_template, request

app = Flask(__name__)

VALOR_M3 = 1500


@app.route("/", methods=["GET", "POST"])
def home():

    resultado = None

    if request.method == "POST":

        profundidade = float(request.form["profundidade"])
        largura = float(request.form["largura"])

        # =========================
        # QUANTIDADES
        # =========================

        # TOCO
        qtd_toco = (3 if profundidade <= 1.5 else 5) * \
                   (3 if largura <= 1.5 else 5)

        # LATERAL PÉ
        qtd_lat = 6 if largura <= 1.5 else 10

        # BASE
        qtd_base = int((profundidade - 0.52) // 0.12)
        if qtd_base < 0:
            qtd_base = 0

        # REFORÇO
        qtd_ref = 4

        # =========================
        # MEDIDAS (metros)
        # =========================

        # TOCO
        toco_larg = 0.08
        toco_prof = 0.10
        toco_alt = 0.08

        # ESPESSURA OUTRAS PEÇAS
        esp = 0.02

        # =========================
        # VOLUMES
        # =========================

        # volume tocos
        vol_toco = qtd_toco * (toco_larg * toco_prof * toco_alt)

        # volume laterais
        vol_lat = qtd_lat * (0.10 * profundidade * esp)

        # volume bases
        vol_base = qtd_base * (0.08 * largura * esp)

        # volume reforços
        vol_ref = qtd_ref * (0.13 * largura * esp)

        volume_total = vol_toco + vol_lat + vol_base + vol_ref

        valor = volume_total * VALOR_M3

        resultado = {
            "valor": round(valor, 2),
            "toco_qtd": qtd_toco,
            "lat_qtd": qtd_lat,
            "base_qtd": qtd_base,
            "ref_qtd": qtd_ref
        }

    admin = request.args.get("admin")

    return render_template(
        "index.html",
        resultado=resultado,
        admin=admin
    )


if __name__ == "__main__":
    app.run(debug=True)
