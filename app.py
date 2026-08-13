import pandas as pd
import requests
import streamlit as st

from api_cliente import consultar_estaciones
from servicio import estaciones_mas_cercanas


st.set_page_config(
    page_title="Servicio Público en la Nube",
    page_icon="🚓",
    layout="wide",
)

st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(180deg, #f7fbff 0%, #ffffff 45%);
        }

        .hero {
            padding: 1.4rem 1.6rem;
            border-radius: 18px;
            background: linear-gradient(135deg, #0d47a1, #1976d2);
            color: white;
            margin-bottom: 1.2rem;
            box-shadow: 0 8px 24px rgba(13, 71, 161, 0.16);
        }

        .hero h1 {
            margin: 0;
            font-size: 2.1rem;
        }

        .hero p {
            margin: .45rem 0 0;
            font-size: 1rem;
            opacity: .95;
        }

        .station-card {
            background: #ffffff;
            border: 1px solid #dbe7f3;
            border-radius: 16px;
            padding: 1rem;
            min-height: 155px;
            box-shadow: 0 5px 16px rgba(0, 0, 0, 0.05);
        }

        .station-number {
            display: inline-block;
            background: #0d47a1;
            color: white;
            width: 32px;
            height: 32px;
            line-height: 32px;
            text-align: center;
            border-radius: 50%;
            font-weight: 700;
            margin-bottom: .6rem;
        }

        .station-name {
            font-size: 1.05rem;
            font-weight: 700;
            color: #10233f;
            margin-bottom: .45rem;
        }

        .distance {
            color: #0d47a1;
            font-size: 1.25rem;
            font-weight: 800;
        }

        .small-note {
            color: #53657a;
            font-size: .88rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def obtener_api_url():
    try:
        return str(st.secrets["API_URL"]).strip().rstrip("/")
    except Exception:
        return ""


st.markdown(
    """
    <div class="hero">
        <h1>🚓 Servicio Público en la Nube</h1>
        <p>
            Ingresa una coordenada y encuentra las 3 estaciones policiales
            más cercanas usando distancia geográfica.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

api_url = obtener_api_url()

if api_url:
    st.success(f"API REST configurada: {api_url}")
else:
    st.warning(
        "La variable API_URL todavía no está configurada. "
        "La aplicación funcionará en modo local para pruebas. "
        "Para la entrega final configura la URL pública de tu API en Streamlit Secrets."
    )

col_form, col_info = st.columns([1.4, 1])

with col_form:
    st.subheader("📍 Ingresa tus coordenadas")

    with st.form("form_busqueda"):
        latitud = st.number_input(
            "Latitud",
            min_value=-90.0,
            max_value=90.0,
            value=14.0818,
            format="%.6f",
            help="Ejemplo Tegucigalpa: 14.0818",
        )

        longitud = st.number_input(
            "Longitud",
            min_value=-180.0,
            max_value=180.0,
            value=-87.2068,
            format="%.6f",
            help="Ejemplo Tegucigalpa: -87.2068",
        )

        buscar = st.form_submit_button(
            "🔎 Buscar las 3 estaciones más cercanas",
            use_container_width=True,
            type="primary",
        )

with col_info:
    st.subheader("☁️ ¿Cómo funciona?")
    st.markdown(
        """
        1. El usuario ingresa **latitud y longitud**.
        2. El frontend envía las coordenadas al servicio.
        3. La API calcula la distancia con la **fórmula de Haversine**.
        4. Las estaciones se ordenan de menor a mayor distancia.
        5. Se muestran las **3 más cercanas**.
        """
    )

if buscar:
    try:
        with st.spinner("Buscando estaciones cercanas..."):
            if api_url:
                datos = consultar_estaciones(
                    api_url,
                    latitud,
                    longitud,
                    limite=3,
                )
                resultados = datos["estaciones"]
                origen = "API REST pública"
            else:
                resultados = estaciones_mas_cercanas(
                    latitud,
                    longitud,
                    limite=3,
                )
                origen = "modo local de prueba"

        st.divider()
        st.subheader("✅ Estaciones policiales más cercanas")
        st.caption(f"Resultados obtenidos mediante: {origen}")

        columnas = st.columns(3)

        for indice, (columna, estacion) in enumerate(
            zip(columnas, resultados),
            start=1,
        ):
            with columna:
                st.markdown(
                    f"""
                    <div class="station-card">
                        <div class="station-number">{indice}</div>
                        <div class="station-name">{estacion['nombre']}</div>
                        <div class="distance">{estacion['distancia_km']:.2f} km</div>
                        <div class="small-note">
                            Lat: {estacion['lat']:.6f}<br>
                            Lon: {estacion['lon']:.6f}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        st.subheader("🗺️ Mapa")

        puntos_mapa = [
            {
                "lat": latitud,
                "lon": longitud,
                "tipo": "Tu ubicación",
            }
        ]

        for estacion in resultados:
            puntos_mapa.append(
                {
                    "lat": estacion["lat"],
                    "lon": estacion["lon"],
                    "tipo": estacion["nombre"],
                }
            )

        mapa_df = pd.DataFrame(puntos_mapa)
        st.map(mapa_df, latitude="lat", longitude="lon", zoom=11)

        st.subheader("📋 Detalle")

        tabla = pd.DataFrame(resultados).rename(
            columns={
                "nombre": "Estación",
                "lat": "Latitud",
                "lon": "Longitud",
                "distancia_km": "Distancia (km)",
            }
        )

        st.dataframe(
            tabla[["Estación", "Distancia (km)", "Latitud", "Longitud"]],
            use_container_width=True,
            hide_index=True,
        )

    except requests.exceptions.RequestException as error:
        st.error(
            "No fue posible conectarse con la API. "
            "Revisa que la URL esté correcta y que el servicio esté activo."
        )
        st.code(str(error))
    except Exception as error:
        st.error(f"No se pudo completar la búsqueda: {error}")

st.divider()
st.caption(
    "Proyecto académico · Python + Flask + Streamlit · "
    "Búsqueda por distancia geográfica"
)
