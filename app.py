import streamlit as st

st.title("🧠 Detector de Letras T")

st.write("Máquina experimental para reconocer patrones.")

# ==================================
# IMÁGENES BINARIAS
# ==================================

images = {
    "T clásica": [
        [1, 1, 1],
        [0, 1, 0],
        [0, 1, 0]
    ],

    "Cruz": [
        [0, 1, 0],
        [1, 1, 1],
        [0, 1, 0]
    ],

    "X": [
        [1, 0, 1],
        [0, 1, 0],
        [1, 0, 1]
    ]
}

# ==================================
# SELECTOR DE IMAGEN
# ==================================

selected_name = st.selectbox(
    "Selecciona una imagen:",
    list(images.keys())
)

selected_image = images[selected_name]

# ==================================
# MOSTRAR IMAGEN
# ==================================

st.subheader("Imagen seleccionada")

for row in selected_image:

    line = ""

    for pixel in row:

        if pixel == 1:
            line += "⬛ "

        else:
            line += "⬜ "

    st.write(line) 
    # ==================================
# PESOS MANUALES
# ==================================

st.subheader("Ajusta los pesos")

col1, col2, col3 = st.columns(3)

with col1:
    w11 = st.slider("w11", -5.0, 5.0, 2.0)
    w21 = st.slider("w21", -5.0, 5.0, -1.0)
    w31 = st.slider("w31", -5.0, 5.0, -1.0)

with col2:
    w12 = st.slider("w12", -5.0, 5.0, 2.0)
    w22 = st.slider("w22", -5.0, 5.0, 3.0)
    w32 = st.slider("w32", -5.0, 5.0, 3.0)

with col3:
    w13 = st.slider("w13", -5.0, 5.0, 2.0)
    w23 = st.slider("w23", -5.0, 5.0, -1.0)
    w33 = st.slider("w33", -5.0, 5.0, -1.0)
    # ==================================
# MATRIZ DE PESOS
# ==================================

weights = [
    [w11, w12, w13],
    [w21, w22, w23],
    [w31, w32, w33]
]
# ==================================
# CALCULAR PUNTAJE
# ==================================

score = 0

for i in range(3):

    for j in range(3):

        score += selected_image[i][j] * weights[i][j]
        # ==================================
# MOSTRAR SCORE
# ==================================

st.subheader("Puntaje total")

st.metric("Score", round(score, 2))
# ==================================
# UMBRAL (THRESHOLD)
# ==================================

threshold = st.slider(
    "Threshold (umbral de decisión)",
    -10.0,
    20.0,
    5.0
)
# ==================================
# DECISIÓN FINAL
# ==================================

if score >= threshold:
    st.success("✅ La máquina dice: ES una T")
else:
    st.error("❌ La máquina dice: NO es una T")
    # ==================================
# CÁLCULO PASO A PASO
# ==================================

st.subheader("🔍 Cómo se calculó el score")

steps = []

for i in range(3):
    for j in range(3):
        pixel = selected_image[i][j]
        weight = weights[i][j]
        result = pixel * weight

        steps.append(f"({pixel} × {weight}) = {result}")

st.write(" + ".join(steps))
st.subheader("🧱 Imagen en matriz")

st.table(selected_image)

st.subheader("⚖️ Matriz de pesos")

st.table(weights)
st.progress(min(max((score + 20) / 40, 0), 1))