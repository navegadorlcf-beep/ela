
import streamlit as st
import sqlite3

# -------------------------
# Criar banco de dados
# -------------------------
conn = sqlite3.connect("quiz.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS respostas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    resposta TEXT
)
""")
conn.commit()

# -------------------------
# Interface
# -------------------------
st.title("Quiz do Lucio 💙")

nome = st.text_input("Bem-vinda! Escreva o seu primeiro nome:")

if nome:
    st.write(f"Bem-vinda, {nome}!")

    st.subheader("O que você é do Lucio?")

    pergunta1 = st.radio(
        "Escolha uma opção:",
        ["namorada", "mulher", "amiga"]
    )

    if st.button("Enviar resposta"):

        # Salvar no banco
        cursor.execute(
            "INSERT INTO respostas (nome, resposta) VALUES (?, ?)",
            (nome, pergunta1)
        )
        conn.commit()

        # Feedback
        if pergunta1 == "namorada":
            st.success("Muito bom, você ganhou 10 pontos!")

        elif pergunta1 == "mulher":
            st.success("Show! Você ganhou pontuação máxima!")

        elif pergunta1 == "amiga":
            st.error("Que pena, você perdeu todos os pontos!")

        else:
            st.warning("Resposta desconhecida pelo sistema.")

        # Mostrar o que foi salvo
        st.write("### 📋 Sua resposta:")
        st.write(f"Nome: {nome}")
        st.write(f"Resposta: {pergunta1}")

# -------------------------
# Mostrar histórico
# -------------------------
st.write("## 📊 Respostas já enviadas")

cursor.execute("SELECT nome, resposta FROM respostas")
dados = cursor.fetchall()

for n, r in dados:
    st.write(f"👤 {n} → {r}")