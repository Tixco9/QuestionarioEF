import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="Recomendação Personalizada de Atividade Física", layout="wide")

# -----------------------------
# PERFIS BASE
# -----------------------------

profiles = {
    "Ginásio / Musculação": 0,
    "Desportos Coletivos": 0,
    "Desportos Individuais": 0,
    "Atividades ao Ar Livre": 0,
    "Treino em Casa": 0,
    "Yoga / Pilates / Bem-estar": 0
}

# -----------------------------
# HEADER
# -----------------------------

st.title("Sistema Inteligente de Recomendação de Atividade Física")
st.markdown("### Questionário Personalizado com Base em Perfil Comportamental, Motivacional e Físico")

st.divider()

# -----------------------------
# DADOS PESSOAIS
# -----------------------------

col1, col2 = st.columns(2)

with col1:
    idade = st.slider("Idade", 12, 80, 18)
    disponibilidade = st.selectbox(
        "Quantos dias por semana tens disponibilidade?",
        ["1-2 dias", "3-4 dias", "5 ou mais dias"]
    )

with col2:
    prefere = st.radio(
        "Preferes praticar atividade física:",
        ["Sozinho", "Em grupo", "Tanto faz"]
    )

st.divider()

# -----------------------------
# MOTIVAÇÃO
# -----------------------------

motivacao = st.selectbox(
    "Qual é o teu principal objetivo?",
    [
        "Ganhar massa muscular",
        "Perder peso",
        "Melhorar resistência",
        "Reduzir stress",
        "Socializar",
        "Melhorar flexibilidade"
    ]
)

ambiente = st.selectbox(
    "Onde te sentes mais confortável a treinar?",
    [
        "Ginásio",
        "Ao ar livre",
        "Em casa",
        "Campo / Pavilhão desportivo",
        "Ambiente calmo e silencioso"
    ]
)

energia = st.slider("Nível de energia diário", 1, 10, 5)

disciplina = st.slider("Nível de autodisciplina", 1, 10, 5)

competitividade = st.slider("Grau de competitividade", 1, 10, 5)

st.divider()

# -----------------------------
# PROCESSAMENTO LÓGICO
# -----------------------------

if motivacao == "Ganhar massa muscular":
    profiles["Ginásio / Musculação"] += 3

if motivacao == "Perder peso":
    profiles["Ginásio / Musculação"] += 2
    profiles["Atividades ao Ar Livre"] += 2

if motivacao == "Melhorar resistência":
    profiles["Desportos Individuais"] += 3
    profiles["Atividades ao Ar Livre"] += 2

if motivacao == "Reduzir stress":
    profiles["Yoga / Pilates / Bem-estar"] += 4

if motivacao == "Socializar":
    profiles["Desportos Coletivos"] += 4

if motivacao == "Melhorar flexibilidade":
    profiles["Yoga / Pilates / Bem-estar"] += 3


if ambiente == "Ginásio":
    profiles["Ginásio / Musculação"] += 3

if ambiente == "Ao ar livre":
    profiles["Atividades ao Ar Livre"] += 3

if ambiente == "Em casa":
    profiles["Treino em Casa"] += 3

if ambiente == "Campo / Pavilhão desportivo":
    profiles["Desportos Coletivos"] += 3

if ambiente == "Ambiente calmo e silencioso":
    profiles["Yoga / Pilates / Bem-estar"] += 3


if prefere == "Sozinho":
    profiles["Desportos Individuais"] += 2
    profiles["Treino em Casa"] += 2

if prefere == "Em grupo":
    profiles["Desportos Coletivos"] += 3

if energia >= 8:
    profiles["Desportos Coletivos"] += 2
    profiles["Atividades ao Ar Livre"] += 2

if disciplina >= 8:
    profiles["Treino em Casa"] += 2

if competitividade >= 7:
    profiles["Desportos Coletivos"] += 3


# -----------------------------
# RESULTADOS
# -----------------------------

if st.button("Gerar Recomendação Personalizada"):

    perfil_final = max(profiles, key=profiles.get)

    st.subheader("Resultado Personalizado")
    st.success(f"O perfil mais adequado para ti é: **{perfil_final}**")

    explicacoes = {
        "Ginásio / Musculação": "A tua motivação está orientada para objetivos físicos mensuráveis. Ambientes estruturados e progressão de carga favorecem o teu perfil.",
        "Desportos Coletivos": "O teu nível de competitividade e preferência social indicam forte adaptação a contextos cooperativos e dinâmicos.",
        "Desportos Individuais": "Tens perfil autónomo e foco interno, ideal para modalidades como corrida, natação ou ciclismo.",
        "Atividades ao Ar Livre": "Energia elevada e preferência por espaços abertos sugerem melhor desempenho em caminhada, trilhos ou corrida exterior.",
        "Treino em Casa": "Disciplina e autonomia indicam capacidade de manter consistência sem necessidade de ambiente externo.",
        "Yoga / Pilates / Bem-estar": "O teu objetivo principal é equilíbrio e redução de stress, beneficiando de práticas mente-corpo."
    }

    st.markdown("### Justificação Científica")
    st.info(explicacoes[perfil_final])

    st.markdown("### Plano Semanal Sugerido")

    plano = {
        "Ginásio / Musculação": ["Seg: Peito/Tríceps", "Qua: Costas/Bíceps", "Sex: Pernas", "Sáb: Cardio leve"],
        "Desportos Coletivos": ["Ter: Treino equipa", "Qui: Jogo ou treino tático", "Sáb: Competição"],
        "Desportos Individuais": ["Seg: Corrida 5km", "Qua: Intervalado", "Sex: Treino resistência"],
        "Atividades ao Ar Livre": ["Seg: Caminhada 45min", "Qua: Trilho", "Sáb: Corrida leve"],
        "Treino em Casa": ["Seg: HIIT 20min", "Qua: Core + Pernas", "Sex: Full Body"],
        "Yoga / Pilates / Bem-estar": ["Seg: Yoga 30min", "Qua: Alongamentos", "Sex: Pilates"]
    }

    for dia in plano[perfil_final]:
        st.write("•", dia)

    st.markdown("### Distribuição de Compatibilidade")

    df = pd.DataFrame(list(profiles.items()), columns=["Perfil", "Pontuação"])
    st.bar_chart(df.set_index("Perfil"))
