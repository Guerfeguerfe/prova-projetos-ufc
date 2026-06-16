import random
from datetime import datetime
import streamlit as st
from professor import painel_professor

from config import (
    INSTITUICAO,
    CENTRO,
    DEPARTAMENTO,
    PROFESSOR,
    PROVAS_DISPONIVEIS
)

from banco_questoes import BANCO_QUESTOES

from funcoes import (
    matricula_ja_usou,
    calcular_nota,
    salvar_resultado
)

from estilo import aplicar_estilo, cabecalho, rodape


st.set_page_config(
    page_title="Sistema Institucional de Avaliações",
    layout="centered"
)

aplicar_estilo()


def iniciar_estado():
    valores = {
        "prova_iniciada": False,
        "finalizada": False,
        "questao_atual": 0,
        "respostas": {},
        "inicio": None,
        "confirmando": False,
        "prova_id": None,
        "nome": "",
        "matricula": "",
        "escolha_temporaria": None,
        "alternativas_embaralhadas": {}
    }

    for chave, valor in valores.items():
        if chave not in st.session_state:
            st.session_state[chave] = valor


def tela_encerrada():
    if st.query_params.get("status") == "encerrada":
        cabecalho()
        st.markdown(
            """
            <div class="final-card">
                <h2>✅ Avaliação encerrada</h2>
                <p>Sua prova já foi enviada e registrada com sucesso.</p>
                <p>Você não precisa realizar nenhuma outra ação.</p>
                <p>Esta página já pode ser fechada.</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        rodape()
        st.stop()


def mostrar_cabecalho():
    cabecalho()

    st.markdown(
        f"""
        <div class="card">
            <h3>{CENTRO}</h3>
            <p><strong>{DEPARTAMENTO}</strong></p>
            <p>{PROFESSOR}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def pagina_inicial():
    mostrar_cabecalho()

    st.header("Seleção da avaliação")

    prova_id = st.selectbox(
        "Escolha a avaliação:",
        list(PROVAS_DISPONIVEIS.keys()),
        format_func=lambda x: (
            f"{PROVAS_DISPONIVEIS[x]['disciplina']} - "
            f"{PROVAS_DISPONIVEIS[x]['titulo']}"
        )
    )

    prova_info = PROVAS_DISPONIVEIS[prova_id]
    questoes = BANCO_QUESTOES[prova_id]

    st.markdown(
        f"""
        <div class="card">
            <h3>Informações da prova</h3>
            <p><strong>Disciplina:</strong> {prova_info['disciplina']}</p>
            <p><strong>Avaliação:</strong> {prova_info['titulo']}</p>
            <p><strong>Data:</strong> {prova_info['data']}</p>
            <p><strong>Tempo máximo:</strong> {prova_info['tempo_minutos']} minutos</p>
            <p><strong>Valor total:</strong> {prova_info['valor_total']} pontos</p>
            <p><strong>Número de questões:</strong> {len(questoes)}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.header("Orientações")

    st.info(
        f"""
        1. A prova terá duração máxima de {prova_info['tempo_minutos']} minutos.  
        2. Cada questão será apresentada separadamente.  
        3. Apenas uma alternativa é correta em cada questão.  
        4. Após confirmar definitivamente uma resposta, não será possível alterá-la.  
        5. O aluno terá apenas uma tentativa por matrícula nesta avaliação.  
        6. A prova vale de 0 a {prova_info['valor_total']} pontos.  
        7. A nota será apresentada automaticamente ao final.
        """
    )

    nome = st.text_input("Nome completo")
    matricula = st.text_input("Matrícula")

    if st.button("Iniciar prova"):
        if nome.strip() == "" or matricula.strip() == "":
            st.warning("Preencha nome e matrícula antes de iniciar.")
            return

        if matricula_ja_usou(matricula, prova_id):
            st.query_params["status"] = "encerrada"
            st.rerun()

        st.session_state.prova_id = prova_id
        st.session_state.nome = nome
        st.session_state.matricula = matricula
        st.session_state.prova_iniciada = True
        st.session_state.inicio = datetime.now()
        st.session_state.questao_atual = 0
        st.session_state.respostas = {}
        st.session_state.confirmando = False
        st.session_state.finalizada = False
        st.session_state.escolha_temporaria = None
        st.session_state.alternativas_embaralhadas = {}

        st.query_params["status"] = "iniciada"
        st.rerun()

    rodape()


def tempo_restante(prova_info):
    tempo_decorrido = datetime.now() - st.session_state.inicio
    limite = prova_info["tempo_minutos"] * 60
    restantes = limite - int(tempo_decorrido.total_seconds())

    if restantes <= 0:
        st.session_state.finalizada = True
        return 0, 0

    return restantes // 60, restantes % 60


def obter_alternativas(q):
    qid = q["id"]

    if qid not in st.session_state.alternativas_embaralhadas:
        itens = list(q["alternativas"].items())
        random.shuffle(itens)

        letras_visiveis = ["A", "B", "C", "D", "E"]
        mapa = {}

        for letra_visual, (letra_original, texto) in zip(letras_visiveis, itens):
            mapa[letra_visual] = {
                "letra_original": letra_original,
                "texto": texto
            }

        st.session_state.alternativas_embaralhadas[qid] = mapa

    return st.session_state.alternativas_embaralhadas[qid]


def mostrar_info_prova(prova_info, minutos, segundos):
    st.markdown(
        f"""
        <div class="cronometro">
            ⏱ Tempo restante: {minutos:02d}:{segundos:02d}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="info-aluno">
            <strong>Aluno:</strong> {st.session_state.nome}<br>
            <strong>Matrícula:</strong> {st.session_state.matricula}<br>
            <strong>Avaliação:</strong> {prova_info['disciplina']} - {prova_info['titulo']}
        </div>
        """,
        unsafe_allow_html=True
    )


def mostrar_questao(q, indice, total):
    alternativas = obter_alternativas(q)

    st.progress((indice + 1) / total)

    st.markdown(
        f"""
        <div class="questao-card">
            <h3>Questão {indice + 1} de {total}</h3>
            <p><strong>Valor:</strong> {q['valor']} ponto(s)</p>
            <p>{q['pergunta']}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    opcoes = list(alternativas.keys())

    escolha = st.radio(
        "Escolha uma alternativa:",
        opcoes,
        format_func=lambda x: f"{x}) {alternativas[x]['texto']}",
        key=f"questao_{q['id']}"
    )

    if not st.session_state.confirmando:
        if st.button("Confirmar resposta"):
            st.session_state.confirmando = True
            st.session_state.escolha_temporaria = escolha
            st.rerun()
    else:
        confirmar_resposta(q, alternativas)


def confirmar_resposta(q, alternativas):
    escolha_temp = st.session_state.escolha_temporaria

    st.warning("Esta resposta não poderá ser alterada posteriormente.")

    st.success(
        f"Você selecionou: {escolha_temp}) {alternativas[escolha_temp]['texto']}"
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Voltar e revisar"):
            st.session_state.confirmando = False
            st.session_state.escolha_temporaria = None
            st.rerun()

    with col2:
        if st.button("Confirmar definitivamente"):
            letra_original = alternativas[escolha_temp]["letra_original"]

            st.session_state.respostas[q["id"]] = letra_original
            st.session_state.questao_atual += 1
            st.session_state.confirmando = False
            st.session_state.escolha_temporaria = None

            prova_id = st.session_state.prova_id
            total = len(BANCO_QUESTOES[prova_id])

            if st.session_state.questao_atual >= total:
                st.session_state.finalizada = True

            st.rerun()


def tela_prova():
    prova_id = st.session_state.prova_id
    prova_info = PROVAS_DISPONIVEIS[prova_id]
    questoes = BANCO_QUESTOES[prova_id]

    minutos, segundos = tempo_restante(prova_info)

    mostrar_cabecalho()
    mostrar_info_prova(prova_info, minutos, segundos)

    indice = st.session_state.questao_atual
    total = len(questoes)

    if not st.session_state.finalizada and indice < total:
        mostrar_questao(questoes[indice], indice, total)
    else:
        finalizar_prova(prova_id, prova_info)


def finalizar_prova(prova_id, prova_info):
    nota = calcular_nota(prova_id, st.session_state.respostas)

    salvar_resultado(
        st.session_state.nome,
        st.session_state.matricula,
        prova_id,
        prova_info,
        nota,
        st.session_state.respostas,
        st.session_state.inicio
    )

    st.query_params["status"] = "encerrada"

    st.markdown(
        f"""
        <div class="final-card">
            <h2>✅ Avaliação concluída</h2>
            <p>Sua prova foi enviada e registrada com sucesso.</p>
            <h1>Nota final: {nota:.2f} / {prova_info['valor_total']:.2f}</h1>
            <p>Você já pode fechar esta página do navegador.</p>
            <p><strong>Obrigado pela participação.</strong></p>
        </div>
        """,
        unsafe_allow_html=True
    )

    rodape()
    st.stop()


# ===========================================================
# EXECUÇÃO PRINCIPAL
# ===========================================================

iniciar_estado()

# Painel administrativo
if st.query_params.get("admin") == "1":
    painel_professor()
    st.stop()

# Tela de encerramento
tela_encerrada()

# Aplicação do aluno
if st.session_state.prova_iniciada:
    tela_prova()
else:
    pagina_inicial()