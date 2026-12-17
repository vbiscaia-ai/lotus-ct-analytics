"""Lotus CT Analytics — versão pública. Resultados locais não devem ser publicados."""
import argparse
from pathlib import Path
import pandas as pd

def converter_data(valor):
    texto = str(valor).strip()

    data = pd.to_datetime(
        texto,
        format="%d/%m/%Y",
        errors="coerce"
    )

    if pd.isna(data):
        data = pd.to_datetime(
            texto,
            format="%Y-%m-%d",
            errors="coerce"
        )

    return data

def classificar(valor):

    if valor >= 75:
        return "PROVAVEL_GRADE_FIXA"

    if valor >= 40:
        return "REVISAR"

    return "EVENTUAL_OU_TRANSICAO"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entrada", type=Path, required=True)
    parser.add_argument("--saida", type=Path, default=Path(__file__).resolve().parents[2] / "data" / "trusted" / "auditoria")
    args = parser.parse_args()
    ARQUIVO = ARQUIVO_ENTRADA = args.entrada
    PASTA_SAIDA = args.saida
    PASTA_SAIDA.mkdir(parents=True, exist_ok=True)
    HORARIOS_REGULARES = [
        "05:00 - 06:00",
        "06:00 - 07:00",
        "07:00 - 08:00",
        "08:00 - 09:00",
        "08:30 - 09:30",
        "09:00 - 10:00",
        "12:00 - 13:00",
        "16:00 - 17:00",
        "17:00 - 18:00",
        "18:00 - 19:00",
        "19:00 - 20:00",
        "20:00 - 21:00",
    ]

    df = pd.read_csv(
        ARQUIVO,
        dtype={"aluno_id": "string"}
    )

    df["data_aula"] = df["data_aula"].apply(converter_data)

    df["horario_aula"] = (
        df["horario_aula"]
        .astype("string")
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )

    df = df[
        df["horario_aula"].isin(HORARIOS_REGULARES)
    ].copy()

    df["ano"] = df["data_aula"].dt.year

    df["mes_numero"] = df["data_aula"].dt.month

    df["numero_dia_semana"] = df["data_aula"].dt.dayofweek

    dias = {
        0: "Segunda",
        1: "Terça",
        2: "Quarta",
        3: "Quinta",
        4: "Sexta",
        5: "Sábado",
        6: "Domingo"
    }

    df["dia_semana"] = (
        df["numero_dia_semana"].map(dias)
    )

    observado = (
        df.groupby(
            [
                "ano",
                "mes_numero",
                "numero_dia_semana",
                "dia_semana",
                "horario_aula"
            ]
        )
        .agg(
            dias_com_presenca=("data_aula", "nunique"),
            total_presencas=("aluno_id", "size"),
            primeira_ocorrencia=("data_aula", "min"),
            ultima_ocorrencia=("data_aula", "max")
        )
        .reset_index()
    )

    if df["data_aula"].dropna().empty:
        raise ValueError("Nenhuma data válida em horário regular.")
    inicio = df["data_aula"].min().normalize()

    fim = df["data_aula"].max().normalize()

    calendario = pd.DataFrame({
        "data": pd.date_range(
            start=inicio,
            end=fim,
            freq="D"
        )
    })

    calendario["ano"] = calendario["data"].dt.year

    calendario["mes_numero"] = calendario["data"].dt.month

    calendario["numero_dia_semana"] = calendario["data"].dt.dayofweek

    dias_mes = (
        calendario.groupby(
            [
                "ano",
                "mes_numero",
                "numero_dia_semana"
            ]
        )
        .size()
        .reset_index(
            name="ocorrencias_dia_mes"
        )
    )

    grade = observado.merge(
        dias_mes,
        on=[
            "ano",
            "mes_numero",
            "numero_dia_semana"
        ],
        how="left"
    )

    grade["cobertura_pct"] = (
        grade["dias_com_presenca"]
        / grade["ocorrencias_dia_mes"]
        * 100
    ).round(1)

    grade["classificacao"] = (
        grade["cobertura_pct"]
        .apply(classificar)
    )

    grade = grade.sort_values(
        [
            "ano",
            "mes_numero",
            "numero_dia_semana",
            "horario_aula"
        ]
    )

    grade.to_csv(
        PASTA_SAIDA / "09_grade_historica_provavel.csv",
        index=False,
        encoding="utf-8-sig",
        date_format="%Y-%m-%d"
    )

    sextas = grade[
        grade["numero_dia_semana"] == 4
    ].copy()

    sextas.to_csv(
        PASTA_SAIDA / "10_grade_historica_sextas.csv",
        index=False,
        encoding="utf-8-sig",
        date_format="%Y-%m-%d"
    )

    print("=" * 80)

    print("GRADE HISTÓRICA PROVÁVEL")

    print("=" * 80)

    print(
        f"Combinações mês/dia/horário analisadas: "
        f"{len(grade):,}"
    )

    print()

    print("SEXTA-FEIRA:")

    print("-" * 80)

    print(
        sextas[
            [
                "ano",
                "mes_numero",
                "horario_aula",
                "dias_com_presenca",
                "ocorrencias_dia_mes",
                "cobertura_pct",
                "classificacao"
            ]
        ].to_string(index=False)
    )

    print()

    print("Arquivos criados:")

    print("09_grade_historica_provavel.csv")

    print("10_grade_historica_sextas.csv")

if __name__ == "__main__":
    main()
