import streamlit as st
import plotly.graph_objects as go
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
    accion = st.slider("💥 Acción", 0, 5, 4)
    scifi = st.slider("🚀 Ciencia Ficción", 0, 5, 5)
    drama = st.slider("🎭 Drama", 0, 5, 1)
with col2:
    comedia = st.slider("😂 Comedia", 0, 5, 1)
    suspenso = st.slider("🕵️ Suspenso", 0, 5, 3)

perfil = list((accion, scifi, drama, comedia, suspenso))
categorias = ["Acción", "Ciencia Ficción", "Drama", "Comedia", "Suspenso"]

st.divider()
st.subheader("✨ Top Recomendaciones para ti")

motor = MotorRecomendacion(peliculas_db)
recomendaciones = motor.recomendar(perfil, top_n=4)

for pos, (titulo, afinidad) in enumerate(recomendaciones, 1):
    st.write(f"**{pos}. {titulo}** — `{afinidad:.1f}% Match`")
    st.progress(int(afinidad))

# --- GRÁFICA DE RADAR COMPARATIVA ---
st.divider()
ganadora_titulo, ganadora_afinidad = recomendaciones[0]
ganadora_vector = peliculas_db[ganadora_titulo]

st.subheader(f"🕸️ Comparación Vectorial: Tú vs. {ganadora_titulo}")

fig = go.Figure()

# Polígono del Usuario
fig.add_trace(go.Scatterpolar(
    r=perfil + [perfil[0]],
    theta=categorias + [categorias[0]],
    fill='toself',
    name='Tu Perfil',
    line_color='#FF4B4B',
    fillcolor='rgba(255, 75, 75, 0.25)'
))

# Polígono de la Película Ganadora
fig.add_trace(go.Scatterpolar(
    r=ganadora_vector + [ganadora_vector[0]],
    theta=categorias + [categorias[0]],
    fill='toself',
    name=ganadora_titulo,
    line_color='#00D4FF',
    fillcolor='rgba(0, 212, 255, 0.25)'
))

fig.update_layout(
    polar=dict(
        radialaxis=dict(visible=True, range=[0, 5], showticklabels=True, gridcolor="rgba(255,255,255,0.2)"),
        angularaxis=dict(gridcolor="rgba(255,255,255,0.2)"),
        bgcolor="rgba(0,0,0,0)"
    ),
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(color="white", size=13),
    showlegend=True,
    legend=dict(orientation="h", yanchor="bottom", y=1.1, xanchor="center", x=0.5),
    margin=dict(l=40, r=40, t=40, b=40)
)

st.plotly_chart(fig, use_container_width=True)
