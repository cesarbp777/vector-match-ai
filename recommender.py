import math

class MotorRecomendacion:
    def __init__(self, catalogo):
        self.catalogo = catalogo

    def _producto_punto(self, vec_a, vec_b):
        return sum(a * b for a, b in zip(vec_a, vec_b))

    def _magnitud(self, vec):
        return math.sqrt(sum(x ** 2 for x in vec))

    def similitud_coseno(self, vec_a, vec_b):
        """Calcula la similitud angular entre dos vectores (0.0 a 1.0)."""
        denominador = self._magnitud(vec_a) * self._magnitud(vec_b)
        if denominador == 0:
            return 0.0
        return self._producto_punto(vec_a, vec_b) / denominador

    def recomendar(self, perfil_usuario, top_n=3):
        resultados = []
        for titulo, vector_item in self.catalogo.items():
            afinidad = self.similitud_coseno(perfil_usuario, vector_item)
            resultados.append((titulo, afinidad * 100))
        
        # Ordenar de mayor a menor afinidad
        resultados.sort(key=lambda x: x[1], reverse=True)
        return resultados[:top_n]

def dibujar_barra(porcentaje, largo=20):
    llenos = int((porcentaje / 100) * largo)
    return "█" * llenos + "░" * (largo - llenos)

# --- BASE DE DATOS VECTORIAL ---
# Dimensiones: [Acción, Ciencia Ficción, Drama, Comedia, Suspenso]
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

# --- INTERFAZ DE CONSOLA ---
print("╔══════════════════════════════════════════════════════╗")
print("║   🎬 VECTOR-MATCH AI: MOTOR DE RECOMENDACIÓN v2.0    ║")
print("╚══════════════════════════════════════════════════════╝")
print("Califica tu interés del 0 al 5 en cada género:\n")

generos = ["Acción", "Ciencia Ficción", "Drama", "Comedia", "Suspenso"]
perfil = []

for genero in generos:
    while True:
        try:
            valor = float(input(f"  ▸ {genero:<16}: "))
            if 0 <= valor <= 5:
                perfil.append(valor)
                break
            print("    ⚠️ Ingresa un número entre 0 y 5.")
        except ValueError:
            print("    ⚠️ Entrada inválida. Usa números.")

motor = MotorRecomendacion(peliculas_db)
recomendaciones = motor.recomendar(perfil, top_n=4)

print("\n════════════════════════════════════════════════════════")
print("✨ TOP RECOMENDACIONES SEGÚN TU PERFIL VECTORIAL:")
print("════════════════════════════════════════════════════════")

for posicion, (titulo, afinidad) in enumerate(recomendaciones, 1):
    barra = dibujar_barra(afinidad)
    print(f"{posicion}. {titulo:<18} | {barra} | {afinidad:5.1f}% Match")
