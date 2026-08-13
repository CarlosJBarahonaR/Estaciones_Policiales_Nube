from flask import Flask, jsonify, request
from servicio import estaciones_mas_cercanas

app = Flask(__name__)


@app.get("/")
def inicio():
    return jsonify(
        {
            "servicio": "API de estaciones policiales cercanas",
            "estado": "activo",
            "uso": "/estaciones?lat=14.0818&lon=-87.2068&limite=3",
        }
    )


@app.get("/estaciones")
def buscar_estaciones():
    try:
        lat = request.args.get("lat", type=float)
        lon = request.args.get("lon", type=float)
        limite = request.args.get("limite", default=3, type=int)

        if lat is None or lon is None:
            return (
                jsonify(
                    {
                        "error": "Debes enviar los parámetros lat y lon.",
                        "ejemplo": "/estaciones?lat=14.0818&lon=-87.2068&limite=3",
                    }
                ),
                400,
            )

        estaciones = estaciones_mas_cercanas(lat, lon, limite)

        return jsonify(
            {
                "consulta": {
                    "lat": lat,
                    "lon": lon,
                    "limite": limite,
                },
                "cantidad": len(estaciones),
                "estaciones": estaciones,
            }
        )

    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except Exception:
        return jsonify({"error": "Ocurrió un error interno en el servicio."}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
