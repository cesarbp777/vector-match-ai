import streamlit as st
import math

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(page_title="Vector-Match AI", page_icon="🎬", layout="centered")

class MotorRecomendacion:
    def __init__(self, catalogo):
        self.catalogo = catalogo

    def _producto_punto(self, vec_a, vec_b):
        return sum(a * b for a, b in zip(vec_a, vec_b))

    def _magnitud(self, vec):
        return math.sqrt(sum(x ** 2 for x in vec))

    def similitud_coseno(self, vec_a, vec_b):
        denominador = self._magnitud(vec_a) * self._magnitud(vec_b)
        if denominador == 0:
            return 0.0
        return self._producto_punto(vec_a, vec_b) / denominador

    def recomendar(self, perfil_usuario, top_n=4):
        resultados = []
        for titulo, vector_item in self.catalogo.items():
            afinidad = self.similitud_coseno(perfil_usuario, vector_item)
            resultados.append((titulo, afinidad * 100))
        resultados.sort(key=lambda x: x[1], reverse=True)
        return resultados[:top_n]

# --- BASE DE DATOS VECTORIAL ---
peliculas_db = {
    "Interstellar":    list((2, 5, 4, 0, 3)),
    "Inception":       list((4, 5, 3, 0, 5)),
    "The Dark Knight": list((5, 1, 4, 0, 5)),
    "Superbad":        list((0, 0, 1, 5, 0)),
    "The Martian":     list((2, 5, 3, 2, 2)),
    "Parasite":        list((1, 0, 5, 2, 5)),
    "Deadpool":        list((5, 2, 1, 5, 1)),
    "Arrival":         list((1, 5, 5, 0, 3))
}

# --- INTERFAZ WEB ---
st.title("🎬 Vector-Match AI")
st.subheader("Motor de Recomendación con Similitud del Coseno")
st.write("Ajusta tus preferencias del **0 al 5** en cada género para calcular tu afinidad vectorial:")

col1, col2 = st.columns(2)
with col1:
    accion = st.slider("💥 Acción", 0, 5, 3)
    scifi = st.slider("🚀 Ciencia Ficción", 0, 5, 5)
    drama = st.slider("🎭 Drama", 0, 5, 3)
with col2:
    comedia = st.slider("😂 Comedia", 0, 5, 1)
    suspenso = st.slider("🕵️ Suspenso", 0, 5, 4)

perfil = list((accion, scifi, drama, comedia, suspenso))

st.divider()
st.subheader("✨ Top Recomendaciones para ti")

motor = MotorRecomendacion(peliculas_db)
recomendaciones = motor.recomendar(perfil, top_n=4)

for pos, (titulo, afinidad) in enumerate(recomendaciones, 1):
    st.write(f"**{pos}. {titulo}** — `{afinidad:.1f}% Match`")
    st.progress(int(afinidad))
