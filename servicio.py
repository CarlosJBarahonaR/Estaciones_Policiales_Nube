from math import radians, sin, cos, sqrt, atan2
from database import ESTACIONES


def calcular_distancia_haversine(lat1, lon1, lat2, lon2):
    """Calcula la distancia aproximada entre dos coordenadas en kilómetros."""
    radio_tierra_km = 6371.0

    lat1_rad = radians(lat1)
    lon1_rad = radians(lon1)
    lat2_rad = radians(lat2)
    lon2_rad = radians(lon2)

    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1_rad) * cos(lat2_rad) * sin(dlon / 2) ** 2
    )
    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return radio_tierra_km * c


def validar_coordenadas(lat, lon):
    if not -90 <= lat <= 90:
        raise ValueError("La latitud debe estar entre -90 y 90.")
    if not -180 <= lon <= 180:
        raise ValueError("La longitud debe estar entre -180 y 180.")


def estaciones_mas_cercanas(lat, lon, limite=3):
    """Retorna las estaciones ordenadas de la más cercana a la más lejana."""
    lat = float(lat)
    lon = float(lon)
    limite = int(limite)

    validar_coordenadas(lat, lon)

    if limite < 1:
        raise ValueError("El límite debe ser mayor o igual a 1.")

    limite = min(limite, len(ESTACIONES))

    resultados = []

    for estacion in ESTACIONES:
        distancia = calcular_distancia_haversine(
            lat,
            lon,
            estacion["lat"],
            estacion["lon"],
        )

        resultados.append(
            {
                "nombre": estacion["nombre"],
                "lat": estacion["lat"],
                "lon": estacion["lon"],
                "distancia_km": round(distancia, 2),
            }
        )

    resultados.sort(key=lambda item: item["distancia_km"])
    return resultados[:limite]
