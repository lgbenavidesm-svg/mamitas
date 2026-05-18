import json
import os
from flask import Flask, render_template, jsonify, request, abort

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "sample_data.json")
LINKS_FILE = os.path.join(BASE_DIR, "datawrapper_links.json")

app = Flask(__name__, static_folder="static", template_folder="templates")


def load_json(path):
    with open(path, "r", encoding="utf-8") as handler:
        return json.load(handler)


def save_json(path, payload):
    with open(path, "w", encoding="utf-8") as handler:
        json.dump(payload, handler, indent=2, ensure_ascii=False)


def get_dashboard_context():
    data = load_json(DATA_FILE)
    embeds = load_json(LINKS_FILE)
    daily = data["daily_summary"]
    weekly = data["weekly_summary"]
    latest = daily[-1]
    previous = daily[-2] if len(daily) > 1 else latest

    last_30 = daily[-30:]
    total_clients = sum(item["clients"] for item in last_30)
    total_revenue = sum(item["revenue"] for item in last_30)
    avg_ticket = round(sum(item["avg_ticket"] for item in last_30) / len(last_30), 2)
    avg_stay = round(sum(item["avg_stay_min"] for item in last_30) / len(last_30), 0)

    cards = [
        {
            "title": "Clientes último día",
            "value": latest["clients"],
            "trend": f"{latest['clients'] - previous['clients']:+d}",
            "label": "vs. ayer",
        },
        {
            "title": "Ingresos diario",
            "value": f"${latest['revenue']:,}",
            "trend": f"{latest['revenue'] - previous['revenue']:+d}",
            "label": "vs. ayer",
        },
        {
            "title": "Consumo promedio",
            "value": f"${latest['avg_ticket']:.2f}",
            "trend": f"${avg_ticket:.2f} promedio",
            "label": "últimos 30 días",
        },
        {
            "title": "Tiempo de permanencia",
            "value": f"{int(avg_stay)} min",
            "trend": f"{latest['avg_stay_min']} min hoy",
            "label": "media móvil",
        },
    ]

    top_services = sorted(data["service_mix"], key=lambda item: item["share"], reverse=True)
    payments = data["payment_mix"]

    return {
        "data": data,
        "cards": cards,
        "latest": latest,
        "weekly": weekly[-1],
        "top_services": top_services,
        "payment_mix": payments,
        "embeds": embeds,
        "trends": {
            "total_clients": total_clients,
            "total_revenue": total_revenue,
            "avg_ticket": avg_ticket,
            "avg_stay": int(avg_stay),
        },
    }


@app.route("/")
def dashboard():
    context = get_dashboard_context()
    return render_template("dashboard.html", **context)


@app.route("/api/links", methods=["POST"])
def update_links():
    payload = request.get_json()
    if not payload:
        abort(400, description="Payload JSON requerido")

    current = load_json(LINKS_FILE)
    for key in ["daily_revenue", "customer_trend", "service_mix", "peak_heatmap"]:
        if key in payload and isinstance(payload[key], str) and payload[key].strip():
            current[key] = payload[key].strip()

    save_json(LINKS_FILE, current)
    return jsonify({"status": "success", "message": "Links actualizados correctamente", "links": current})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
