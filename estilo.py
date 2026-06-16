import streamlit as st


def aplicar_estilo():
    st.markdown(
        """
        <style>
        .stApp {
            background-color: #f5f7fb;
        }

        .main .block-container {
            max-width: 900px;
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        .card {
            background-color: white;
            padding: 24px;
            border-radius: 14px;
            box-shadow: 0 4px 14px rgba(0,0,0,0.08);
            margin-bottom: 20px;
        }

        .header-ufc {
            background: linear-gradient(90deg, #003366, #0055a5);
            color: white;
            padding: 24px;
            border-radius: 14px;
            text-align: center;
            margin-bottom: 24px;
        }

        .header-ufc h1 {
            margin-bottom: 4px;
            font-size: 30px;
        }

        .header-ufc h3 {
            margin-top: 0px;
            font-weight: 400;
        }

        .cronometro {
            background-color: #fff3cd;
            border-left: 6px solid #ffb703;
            padding: 14px;
            border-radius: 10px;
            font-size: 20px;
            font-weight: bold;
            margin-bottom: 18px;
        }

        .info-aluno {
            background-color: #eaf2ff;
            border-left: 6px solid #0055a5;
            padding: 14px;
            border-radius: 10px;
            margin-bottom: 18px;
        }

        .questao-card {
            background-color: white;
            padding: 26px;
            border-radius: 14px;
            box-shadow: 0 4px 14px rgba(0,0,0,0.08);
            margin-top: 16px;
        }

        .final-card {
            background-color: white;
            padding: 30px;
            border-radius: 14px;
            box-shadow: 0 4px 14px rgba(0,0,0,0.08);
            text-align: center;
            margin-top: 24px;
        }

        div.stButton > button {
            border-radius: 10px;
            height: 3em;
            font-weight: 600;
            width: 100%;
        }

        .rodape {
            text-align: center;
            color: #666666;
            font-size: 13px;
            margin-top: 30px;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def cabecalho():
    st.markdown(
        """
        <div class="header-ufc">
            <h1>Sistema Institucional de Avaliações</h1>
            <h3>Universidade Federal do Ceará</h3>
        </div>
        """,
        unsafe_allow_html=True
    )


def rodape():
    st.markdown(
        """
        <div class="rodape">
            Universidade Federal do Ceará · Centro de Ciências Agrárias · Departamento de Economia Agrícola
        </div>
        """,
        unsafe_allow_html=True
    )