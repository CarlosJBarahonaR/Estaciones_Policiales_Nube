import pandas as pd
import requests
import streamlit as st
from streamlit_js_eval import get_geolocation

from api_cliente import consultar_estaciones
from servicio import estaciones_mas_cercanas


st.set_page_config(
    page_title="Servicio Público en la Nube",
    page_icon="🚓",
    layout="wide",
)

# Estado inicial
if "latitud" not in st.session_state:
    st.session_state.latitud = 14.0818

if "longitud" not in st.session_state:
    st.session_state.longitud = -87.2068

if "solicitar_ubicacion" not in st.session_state:
    st.session_state.solicitar_ubicacion = False

if "buscar_automaticamente" not in st.session_state:
    st.session_state.buscar_automaticamente = False


st.markdown(
    """
    <style>
        /* Fondo general */
        .stApp {
            background: linear-gradient(180deg, #f7fbff 0%, #ffffff 45%);
        }

        /* Fuerza texto oscuro en el contenido normal */
        [data-testid="stAppViewContainer"],
        [data-testid="stAppViewContainer"] p,
        [data-testid="stAppViewContainer"] li,
        [data-testid="stAppViewContainer"] label,
        [data-testid="stAppViewContainer"] span,
        [data-testid="stAppViewContainer"] h1,
        [data-testid="stAppViewContainer"] h2,
        [data-testid="stAppViewContainer"] h3,
        [data-testid="stAppViewContainer"] h4,
        [data-testid="stAppViewContainer"] h5,
        [data-testid="stAppViewContainer"] h6 {
            color: #111827;
        }

        /* Encabezado */
        .hero {
            padding: 1.4rem 1.6rem;
            border-radius: 18px;
            background: linear-gradient(135deg, #0d47a1, #1976d2);
            margin-bottom: 1.2rem;
            box-shadow: 0 8px 24px rgba(13, 71, 161, 0.16);
        }

        .hero h1,
        .hero p {
            color: #ffffff !important;
        }

        .hero h1 {
            margin: 0;
            font-size: 2.1rem;
        }

        .hero p {
            margin: .45rem 0 0;
            font-size: 1rem;
            opacity: .96;
        }

        /* Alertas */
        [data-testid="stAlert"] p,
        [data-testid="stAlert"] span,
        [data-testid="stAlert"] div {
            color: #111827 !important;
        }

        /* Inputs */
        [data-testid="stNumberInput"] label,
        [data-testid="stNumberInput"] p {
            color: #111827 !important;
            font-weight: 600;
        }

        [data-testid="stNumberInput"] input {
            color: #ffffff !important;
            background-color: #24262d !important;
        }

        /* Texto markdown normal */
        [data-testid="stMarkdownContainer"] p,
        [data-testid="stMarkdownContainer"] li {
            color: #111827;
        }

        /* Subtítulos y captions */
        [data-testid="stCaptionContainer"],
        [data-testid="stCaptionContainer"] p {
            color: #374151 !important;
        }

        /* Cards de estaciones */
        .station-card {
            background: #ffffff;
            border: 1px solid #dbe7f3;
            border-radius: 16px;
            padding: 1rem;
            min-height: 155px;
            box-shadow: 0 5px 16px rgba(0, 0, 0, 0.05);
        }

        .station-card,
        .station-card * {
            color: #111827 !important;
        }

        .station-number {
            display: inline-block;
            background: #0d47a1;
            color: #ffffff !important;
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
            margin-bottom: .45rem;
        }

        .distance {
            color: #0d47a1 !important;
            font-size: 1.25rem;
            font-weight: 800;
        }

        .small-note {
            color: #53657a !important;
            font-size: .88rem;
        }

        /* Tablas */
        [data-testid="stDataFrame"] {
            color: #111827;
        }

        /* Botones */
        .stButton button,
        .stFormSubmitButton button {
            font-weight: 700;
        }

        /* Mantener texto de botones legible */
        .stButton button p,
        .stButton button span,
        .stFormSubmitButton button p,
        .stFormSubmitButton button span {
            color: inherit !important;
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


def ejecutar_busqueda(latitud, longitud, api_url):
    if api_url:
        datos = consultar_estaciones(api_url, latitud, longitud, limite=3)
        return datos["estaciones"], "API REST pública"

    return (
        estaciones_mas_cercanas(latitud, longitud, limite=3),
        "modo local de prueba",
    )


st.markdown(
    """
    <div class="hero">
        <h1>🚓 Servicio Público en la Nube</h1>
        <p>
            Usa tu ubicación actual o ingresa una coordenada para encontrar
            las 3 estaciones policiales más cercanas.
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
        "La aplicación funcionará en modo local para pruebas."
    )

# ---------------------------
# GEOLOCALIZACIÓN DEL NAVEGADOR
# ---------------------------
st.subheader("📍 Ubicación")

col_geo, col_geo_info = st.columns([1, 2])

with col_geo:
    if st.button(
        "📡 Usar mi ubicación actual",
        use_container_width=True,
        type="primary",
    ):
        st.session_state.solicitar_ubicacion = True

with col_geo_info:
    st.info(
        "Al presionar el botón, tu navegador solicitará permiso para compartir "
        "tu ubicación. También puedes escribir las coordenadas manualmente."
    )

if st.session_state.solicitar_ubicacion:
    ubicacion = get_geolocation()

    if ubicacion:
        if "error" in ubicacion:
            codigo = ubicacion["error"].get("code")
            mensaje = ubicacion["error"].get(
                "message", "No fue posible obtener la ubicación."
            )

            if codigo == 1:
                st.error(
                    "Permiso de ubicación rechazado. Puedes habilitarlo en "
                    "el navegador o ingresar las coordenadas manualmente."
                )
            elif codigo == 2:
                st.warning("La ubicación del dispositivo no está disponible.")
            elif codigo == 3:
                st.warning("Se agotó el tiempo intentando obtener la ubicación.")
            else:
                st.warning(f"No se pudo obtener la ubicación: {mensaje}")

        elif "coords" in ubicacion:
            nueva_lat = float(ubicacion["coords"]["latitude"])
            nueva_lon = float(ubicacion["coords"]["longitude"])

            cambio = (
                abs(st.session_state.latitud - nueva_lat) > 0.000001
                or abs(st.session_state.longitud - nueva_lon) > 0.000001
            )

            st.session_state.latitud = nueva_lat
            st.session_state.longitud = nueva_lon
            st.session_state.solicitar_ubicacion = False
            st.session_state.buscar_automaticamente = True

            if cambio:
                st.rerun()

# ---------------------------
# FORMULARIO MANUAL
# ---------------------------
col_form, col_info = st.columns([1.4, 1])

with col_form:
    st.subheader("✍️ Coordenadas")

    with st.form("form_busqueda"):
        latitud = st.number_input(
            "Latitud",
            min_value=-90.0,
            max_value=90.0,
            key="latitud",
            format="%.6f",
            help="Puedes escribirla manualmente o usar tu ubicación actual.",
        )

        longitud = st.number_input(
            "Longitud",
            min_value=-180.0,
            max_value=180.0,
            key="longitud",
            format="%.6f",
            help="Puedes escribirla manualmente o usar tu ubicación actual.",
        )

        buscar_manual = st.form_submit_button(
            "🔎 Buscar las 3 estaciones más cercanas",
            use_container_width=True,
            type="primary",
        )

with col_info:
    st.subheader("☁️ ¿Cómo funciona?")
    st.markdown(
        """
        1. Obtienes tu ubicación actual o ingresas **latitud y longitud**.
        2. El frontend envía las coordenadas al servicio.
        3. La API calcula la distancia con la **fórmula de Haversine**.
        4. Las estaciones se ordenan de menor a mayor distancia.
        5. Se muestran las **3 más cercanas**.
        """
    )

buscar = buscar_manual or st.session_state.buscar_automaticamente

if buscar:
    st.session_state.buscar_automaticamente = False

    try:
        with st.spinner("Buscando estaciones cercanas..."):
            resultados, origen = ejecutar_busqueda(
                st.session_state.latitud,
                st.session_state.longitud,
                api_url,
            )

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
                "lat": st.session_state.latitud,
                "lon": st.session_state.longitud,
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
        st.map(mapa_df, latitude="lat", longitude="lon", zoom=12)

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
    "Geolocalización del navegador + distancia Haversine"
)
