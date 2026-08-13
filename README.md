# Servicio Público en la Nube 🚓

Versión 2 del proyecto.

## Cambios incluidos

- Se corrigió el contraste para que el texto normal se muestre oscuro sobre fondo claro.
- Se agregó el botón **Usar mi ubicación actual**.
- El navegador solicita permiso de geolocalización.
- Al aceptar, la latitud y longitud se cargan automáticamente.
- Después se consultan las 3 estaciones policiales más cercanas.
- También se mantiene la búsqueda manual por coordenadas.

## Dependencias

```bash
pip install -r requirements.txt
```

## API en Render

```text
Build Command:
pip install -r requirements.txt

Start Command:
gunicorn api_servidor:app
```

## Streamlit Secrets

```toml
API_URL = "https://estaciones-policiales-nube.onrender.com"
```

## Importante sobre ubicación

La ubicación se obtiene mediante la API de geolocalización del navegador
(`navigator.geolocation`). El navegador pedirá permiso al usuario. En un
teléfono normalmente puede aprovechar GPS/Wi-Fi/red para estimar la ubicación.

No hace falta una API Key de Google Maps para esta función.
