import streamlit as st
import pandas as pd

from config import (
    INSTITUICAO,
    CENTRO,
    DEPARTAMENTO,
    PROFESSOR,
    SENHA_PROFESSOR
)

from funcoes import carregar_resultados


def painel_professor():
    st.title("Painel do Professor")
    st.subheader(INSTITUICAO)
    st.write(CENTRO)
    st.write(DEPARTAMENTO)
    st.write(PROFESSOR)

    st.markdown("---")

    senha = st.text_input("Senha de acesso", type="password")

    if senha != SENHA_PROFESSOR:
        if senha:
            st.error("Senha incorreta.")
        st.stop()

    st.success("Acesso liberado.")

    df = carregar_resultados()

    if df.empty:
        st.info("Ainda não há resultados registrados.")
        st.stop()

    st.header("Resultados das avaliações")

    st.dataframe(df, use_container_width=True)

    st.markdown("---")

    if "Nota" in df.columns:
        df["Nota_num"] = pd.to_numeric(
            df["Nota"].astype(str).str.replace(",", "."),
            errors="coerce"
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total de provas", len(df))
        col2.metric("Média da turma", f"{df['Nota_num'].mean():.2f}")
        col3.metric("Maior nota", f"{df['Nota_num'].max():.2f}")
        col4.metric("Menor nota", f"{df['Nota_num'].min():.2f}")

        st.markdown("---")

    st.header("Filtrar por avaliação")

    if "Título" in df.columns:
        provas = sorted(df["Título"].dropna().unique())
        prova_escolhida = st.selectbox(
            "Selecione a avaliação:",
            ["Todas"] + provas
        )

        if prova_escolhida != "Todas":
            df_filtrado = df[df["Título"] == prova_escolhida].copy()
        else:
            df_filtrado = df.copy()
    else:
        df_filtrado = df.copy()

    st.dataframe(df_filtrado, use_container_width=True)

    st.markdown("---")

    csv = df_filtrado.to_csv(
        index=False,
        sep=";",
        encoding="utf-8-sig"
    )

    st.download_button(
        label="Baixar resultados em CSV",
        data=csv,
        file_name="resultados_avaliacoes.csv",
        mime="text/csv"
    )

    st.markdown("---")

    st.header("Desempenho por questão")

    colunas_questoes = [
        col for col in df_filtrado.columns
        if col.startswith("Q")
    ]

    if colunas_questoes:
        resumo = []

        for col in colunas_questoes:
            resumo.append({
                "Questão": col,
                "Respostas registradas": df_filtrado[col].notna().sum(),
                "Distribuição das respostas": str(
                    df_filtrado[col].value_counts().to_dict()
                )
            })

        df_resumo = pd.DataFrame(resumo)
        st.dataframe(df_resumo, use_container_width=True)
    else:
        st.info("Ainda não há respostas por questão.")


if __name__ == "__main__":
    st.set_page_config(
        page_title="Painel do Professor",
        layout="wide"
    )

    painel_professor()