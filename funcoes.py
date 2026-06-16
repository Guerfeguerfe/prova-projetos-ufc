import os
import pandas as pd
from datetime import datetime
from banco_questoes import BANCO_QUESTOES

ARQUIVO_RESULTADOS = "resultados.csv"


def carregar_resultados():
    if not os.path.exists(ARQUIVO_RESULTADOS):
        return pd.DataFrame()

    try:
        return pd.read_csv(
            ARQUIVO_RESULTADOS,
            sep=";",
            dtype=str,
            on_bad_lines="skip"
        )
    except Exception:
        return pd.DataFrame()


def matricula_ja_usou(matricula, prova_id):
    df = carregar_resultados()

    if df.empty:
        return False

    if "Matrícula" not in df.columns or "Prova_ID" not in df.columns:
        return False

    filtro = (
        (df["Matrícula"].astype(str) == str(matricula)) &
        (df["Prova_ID"].astype(str) == str(prova_id))
    )

    return filtro.any()


def calcular_nota(prova_id, respostas):
    nota = 0
    questoes = BANCO_QUESTOES[prova_id]

    for q in questoes:
        qid = q["id"]
        if respostas.get(qid, "") == q["correta"]:
            nota += q["valor"]

    return round(nota, 2)


def salvar_resultado(nome, matricula, prova_id, prova_info, nota, respostas, inicio):
    fim = datetime.now()
    tempo_gasto = fim - inicio
    minutos_gastos = round(tempo_gasto.total_seconds() / 60, 2)

    questoes = BANCO_QUESTOES[prova_id]

    registro = {
        "Data": fim.strftime("%d/%m/%Y %H:%M:%S"),
        "Prova_ID": prova_id,
        "Disciplina": prova_info["disciplina"],
        "Título": prova_info["titulo"],
        "Nome": nome,
        "Matrícula": matricula,
        "Nota": nota,
        "Tempo_minutos": minutos_gastos
    }

    for q in questoes:
        qid = q["id"]
        registro[f"Q{qid}"] = respostas.get(qid, "")

    df_novo = pd.DataFrame([registro])

    if os.path.exists(ARQUIVO_RESULTADOS):
        df_novo.to_csv(
            ARQUIVO_RESULTADOS,
            mode="a",
            header=False,
            index=False,
            sep=";",
            encoding="utf-8-sig"
        )
    else:
        df_novo.to_csv(
            ARQUIVO_RESULTADOS,
            index=False,
            sep=";",
            encoding="utf-8-sig"
        )