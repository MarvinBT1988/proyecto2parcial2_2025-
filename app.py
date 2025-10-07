import streamlit as st
import requests

# URL base para la API de Rick and Morty
RICK_AND_MORTY_API = "https://rickandmortyapi.com/api/"

# --- Funciones para interactuar con la API ---

@st.cache_data(ttl=3600)
def buscar_personaje_por_nombre(nombre):
    """
    Busca personajes cuyo nombre contenga la cadena de búsqueda.
    """
    if not nombre:
        return None
        
    nombre_lower = nombre.lower()
    url = f"{RICK_AND_MORTY_API}character/?name={nombre_lower}"
    
    try:
        response = requests.get(url)
        # La API de Rick and Morty devuelve un 404 si no encuentra resultados
        if response.status_code == 404:
            return [] # Devuelve una lista vacía si no hay coincidencias
        
        response.raise_for_status()
        return response.json().get('results', [])
        
    except requests.exceptions.RequestException as e:
        st.error(f"Error al conectar con la API: {e}")
        return None

# --- Estructura de la Aplicación Streamlit ---

# Configuración de la página
st.set_page_config(
    page_title="Rick and Morty Character Finder",
    page_icon="👽",
    layout="wide"
)

st.title("👨‍🚀 Rick and Morty 👽")

# Input de búsqueda
nombre_busqueda = st.text_input("Ingresa el nombre de un personaje (o parte de él) ejemplo rick:")

# Botón para activar la búsqueda
if st.button("Buscar Personaje"):
    if not nombre_busqueda:
        st.warning("Por favor, ingresa un nombre para buscar.")
    else:
        with st.spinner(f"Buscando personajes que contengan '{nombre_busqueda}'..."):
            resultados = buscar_personaje_por_nombre(nombre_busqueda)

        if resultados is None:
            # El error ya fue manejado y mostrado por la función
            pass
            
        elif not resultados:
            st.info(f"¡Oops! No se encontraron personajes con el nombre '{nombre_busqueda}'.")
            
        else:
            st.success(f"Se encontraron {len(resultados)} personaje(s) con la búsqueda.")
            
            # Mostrar los resultados en una disposición de columnas (hasta 4 por fila)
            columnas = st.columns(min(len(resultados), 4))
            
            for i, personaje in enumerate(resultados):
                col = columnas[i % 4]
                
                with col:
                    st.subheader(personaje['name'])
                    
                    # Columna para la imagen
                    if personaje['image']:
                        st.image(personaje['image'], caption=personaje['name'], use_column_width=True)
                    
                    # Mostrar detalles clave
                    st.markdown(f"**Estado:** {personaje['status']}")
                    st.markdown(f"**Especie:** {personaje['species']}")
                    st.markdown(f"**Género:** {personaje['gender']}")
                    st.markdown(f"**Origen:** {personaje['origin']['name']}")
                    st.markdown(f"**Visto por primera vez en:** {personaje['episode'][0].split('/')[-1]} (Episodio)")
                    
                    st.markdown("---") # Separador para mejor visualización