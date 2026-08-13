import requests


def consultar_estaciones(api_url, lat, lon, limite=3, timeout=15):
    """Consume la API REST desde la aplicación Streamlit."""
    if not api_url:
        raise ValueError("No se ha configurado la URL pública de la API.")

    url = f"{api_url.rstrip('/')}/estaciones"

    respuesta = requests.get(
        url,
        params={
            "lat": lat,
            "lon": lon,
            "limite": limite,
        },
        timeout=timeout,
    )

    respuesta.raise_for_status()
    return respuesta.json()
