# Servicio Público en la Nube 🚓

Proyecto académico desarrollado con Python para encontrar las estaciones
policiales más cercanas a una coordenada dada.

## Funcionalidades

- Lista de 8 estaciones/postas con nombre, latitud y longitud.
- API REST con Flask.
- Endpoint que recibe `lat`, `lon` y `limite`.
- Cálculo de distancia mediante la fórmula de Haversine.
- Frontend desarrollado con Streamlit.
- Muestra las 3 estaciones más cercanas.
- Incluye mapa y tabla de resultados.

## Estructura

```text
servicio_publico_nube/
├── app.py
├── api_servidor.py
├── api_cliente.py
├── database.py
├── servicio.py
├── requirements.txt
├── render.yaml
├── README.md
└── .streamlit/
    └── secrets.toml.example
```

## 1. Probar localmente

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Levantar la API:

```bash
python api_servidor.py
```

Probar en el navegador:

```text
http://localhost:5000/estaciones?lat=14.0818&lon=-87.2068&limite=3
```

En otra terminal levantar Streamlit:

```bash
streamlit run app.py
```

Sin `API_URL`, Streamlit entra en modo local de prueba.

## 2. Subir a GitHub

Sube todos los archivos de este proyecto al repositorio.

## 3. Desplegar la API

En Render crea un Web Service conectado al mismo repositorio.

Configuración:

```text
Build Command:
pip install -r requirements.txt

Start Command:
gunicorn api_servidor:app
```

Al finalizar, Render generará una URL parecida a:

```text
https://api-estaciones-policiales.onrender.com
```

Prueba:

```text
https://TU-API.onrender.com/estaciones?lat=14.0818&lon=-87.2068&limite=3
```

## 4. Desplegar el frontend en Streamlit Community Cloud

Selecciona el mismo repositorio y usa como archivo principal:

```text
app.py
```

Luego entra a la configuración de la aplicación y agrega en **Secrets**:

```toml
API_URL = "https://TU-API.onrender.com"
```

Guarda los cambios y reinicia la aplicación.

## 5. Entrega

Entrega la URL pública de Streamlit:

```text
https://tu-proyecto.streamlit.app
```

Si el docente también solicita evidencia de la API, incluye la URL pública del
endpoint de Render.

## Nota sobre los datos

Las coordenadas incluidas son puntos de referencia aproximados para un proyecto
académico en Tegucigalpa/Comayagüela. Pueden sustituirse fácilmente en
`database.py`.
