import streamlit as st
import matplotlib.pyplot as plt
import os

ARQUIVO = "notas_alunos.txt"

st.title("Sistema de Relatórios de Notas")

aba = st.sidebar.selectbox("Escolha uma opção:", ["Cadastrar Aluno", "Relatórios"])

if aba == "Cadastrar Aluno":
    st.header("Cadastro de Aluno")
    nome = st.text_input("Nome do aluno")
    serie = st.selectbox("Série", ["1D", "2D", "3D"])
    n1 = st.number_input("Nota 1", 0.0, 10.0, step=0.5)
    n2 = st.number_input("Nota 2", 0.0, 10.0, step=0.5)
    n3 = st.number_input("Nota 3", 0.0, 10.0, step=0.5)
    if st.button("Salvar"):
        if nome.strip():
            with open(ARQUIVO, "a", encoding="utf-8") as f:
                f.write(f"{nome},{serie},{n1},{n2},{n3}\n")
            st.success(f"Aluno {nome} cadastrado com sucesso!")
        else:
            st.warning("Por favor, insira o nome do aluno.")

else:
    st.header("Relatórios de Desempenho")

    if not os.path.exists(ARQUIVO):
        st.info("Nenhum registro encontrado. Cadastre alunos primeiro.")
    else:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            linhas = f.readlines()

        alunos = []
        for linha in linhas:
            dados = linha.strip().split(",")
            if len(dados) == 5:
                nome, serie, n1, n2, n3 = dados
                media = (float(n1) + float(n2) + float(n3)) / 3
                alunos.append({
                    "nome": nome,
                    "serie": serie,
                    "media": media
                })

        if not alunos:
            st.info("Nenhum registro encontrado.")
        else:
            series = sorted(list(set([a["serie"] for a in alunos])))
            serie_selecionada = st.selectbox("Selecione a série:", series)

            medias = [a["media"] for a in alunos if a["serie"] == serie_selecionada]
            nomes = [a["nome"] for a in alunos if a["serie"] == serie_selecionada]
            media_serie = sum(medias) / len(medias) if medias else 0

            st.subheader(f"Média geral da série {serie_selecionada}: **{media_serie:.2f}**")

            if medias and nomes:
                fig, ax = plt.subplots(figsize=(10, 6))
                cores = ["blue" if m >= 6 else "red" for m in medias]
                ax.bar(nomes, medias, color=cores, edgecolor="black")
                ax.axhline(6, color="gray", linestyle="--", linewidth=1)
                ax.set_ylabel("Média Final")
                ax.set_xlabel("Alunos")
                ax.set_title(f"Distribuição das Médias - Série {serie_selecionada}")
                plt.xticks(rotation=45, ha="right")
                st.pyplot(fig)
            else:
                st.warning("Não há alunos registrados para esta série.")
