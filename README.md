# 🎬 Vector-Match AI: Motor de Recomendación Vectorial

Sistema de recomendación basado en contenido (*Content-Based Filtering*) desarrollado en **Python puro** (sin librerías externas), utilizando **Álgebra Lineal** y **Similitud del Coseno**.

## 🧠 ¿Cómo funciona?
Cada película y las preferencias del usuario se representan como vectores en un espacio de 5 dimensiones:
`[Acción, Ciencia Ficción, Drama, Comedia, Suspenso]`

El algoritmo calcula el ángulo entre el vector del usuario y cada elemento del catálogo mediante la fórmula de **Similitud del Coseno**:

\[\text{Similitud}(A, B) = \frac{A \cdot B}{\Vert{}A\Vert{} \Vert{}B\Vert{}}\]

Cuanto más cercano a `1.0` (100%) sea el resultado, mayor es la afinidad matemática con los gustos del usuario.

## 🚀 Características
- **Cero dependencias:** Implementado únicamente con el módulo estándar `math`.
- **Arquitectura Orientada a Objetos:** Encapsulamiento de operaciones vectoriales en la clase `MotorRecomendacion`.
- **Interfaz visual en consola:** Generación dinámica de barras de afinidad y validación de errores de entrada.

## 💻 Ejemplo de Ejecución
```text
1. Inception          | ██████████████████░░ |  94.2% Match
2. Interstellar       | █████████████████░░░ |  89.5% Match
3. The Martian        | ████████████████░░░░ |  84.1% Match
```

