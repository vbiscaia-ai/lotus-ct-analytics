"""Lotus CT Analytics — versão pública. Resultados locais não devem ser publicados."""
import argparse
from pathlib import Path
import pandas as pd

def converter_data(valor):

    if pd.isna(valor):
        return pd.NaT

    texto = str(valor).strip()

    # Formato original do Tecnofit:
    # DD/MM/YYYY
    data = pd.to_datetime(
        texto,
        format="%d/%m/%Y",
        errors="coerce"
    )

    if not pd.isna(data):
        return data

    # Caso algum arquivo já tenha sido salvo em:
    # YYYY-MM-DD
    data = pd.to_datetime(
        texto,
        format="%Y-%m-%d",
        errors="coerce"
    )

    return data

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

    print()

    print("=" * 80)

    print("DIAGNÓSTICO DA GRADE DE HORÁRIOS - LOTUS CT")

    print("=" * 80)

    print("\nCarregando base...")

    df = pd.read_csv(
        ARQUIVO_ENTRADA,
        dtype={
            "aluno_id": "string"
        }
    )

    print(
        f"Registros carregados: "
        f"{len(df):,}"
    )

    df["data_aula"] = (
        df["data_aula"]
        .apply(
            converter_data
        )
    )

    datas_invalidas = (
        df["data_aula"]
        .isna()
        .sum()
    )

    print(
        f"Datas inválidas após conversão: "
        f"{datas_invalidas:,}"
    )

    data_min = (
        df["data_aula"]
        .min()
    )

    data_max = (
        df["data_aula"]
        .max()
    )

    print()

    print(
        "Primeira data válida:",
        (
            data_min.strftime("%d/%m/%Y")
            if not pd.isna(data_min)
            else "N/A"
        )
    )

    print(
        "Última data válida:",
        (
            data_max.strftime("%d/%m/%Y")
            if not pd.isna(data_max)
            else "N/A"
        )
    )

    df["horario_aula"] = (
        df["horario_aula"]
        .astype("string")
        .str.strip()
        .str.replace(
            r"\s+",
            " ",
            regex=True
        )
    )

    df["tipo_horario"] = (
        df["horario_aula"]
        .apply(
            lambda x:
                "REGULAR"
                if pd.notna(x) and x in HORARIOS_REGULARES
                else "ESPECIAL_OPEN_BOX"
        )
    )

    resumo_todos = (
        df.groupby(
            [
                "horario_aula",
                "tipo_horario"
            ],
            dropna=False
        )
        .agg(
            presencas=(
                "aluno_id",
                "size"
            ),
            dias_com_presenca=(
                "data_aula",
                "nunique"
            ),
            primeira_data=(
                "data_aula",
                "min"
            ),
            ultima_data=(
                "data_aula",
                "max"
            )
        )
        .reset_index()
        .sort_values(
            "horario_aula"
        )
    )

    resumo_todos["primeira_data"] = (
        resumo_todos[
            "primeira_data"
        ]
        .dt.strftime(
            "%d/%m/%Y"
        )
    )

    resumo_todos["ultima_data"] = (
        resumo_todos[
            "ultima_data"
        ]
        .dt.strftime(
            "%d/%m/%Y"
        )
    )

    print()

    print("=" * 80)

    print("TODOS OS HORÁRIOS ENCONTRADOS")

    print("=" * 80)

    print(
        resumo_todos.to_string(
            index=False
        )
    )

    df_regular = (
        df[
            df[
                "tipo_horario"
            ] == "REGULAR"
        ]
        .copy()
    )

    print()

    print("=" * 80)

    print("BASE DE AULAS REGULARES")

    print("=" * 80)

    print(
        f"Presenças consideradas: "
        f"{len(df_regular):,}"
    )

    print(
        f"Presenças removidas "
        f"(Open Box/especiais): "
        f"{len(df) - len(df_regular):,}"
    )

    resumo_regular = (
        df_regular.groupby(
            "horario_aula"
        )
        .agg(
            presencas=(
                "aluno_id",
                "size"
            ),
            dias_com_presenca=(
                "data_aula",
                "nunique"
            ),
            primeira_data=(
                "data_aula",
                "min"
            ),
            ultima_data=(
                "data_aula",
                "max"
            )
        )
        .reset_index()
        .sort_values(
            "horario_aula"
        )
    )

    resumo_regular[
        "primeira_data"
    ] = (
        resumo_regular[
            "primeira_data"
        ]
        .dt.strftime(
            "%d/%m/%Y"
        )
    )

    resumo_regular[
        "ultima_data"
    ] = (
        resumo_regular[
            "ultima_data"
        ]
        .dt.strftime(
            "%d/%m/%Y"
        )
    )

    print()

    print("HORÁRIOS REGULARES:")

    print("-" * 80)

    print(
        resumo_regular.to_string(
            index=False
        )
    )

    df_regular["ano"] = (
        df_regular[
            "data_aula"
        ]
        .dt.year
    )

    df_regular["mes_numero"] = (
        df_regular[
            "data_aula"
        ]
        .dt.month
    )

    df_regular["mes"] = (
        df_regular[
            "data_aula"
        ]
        .dt.month
        .map({
            1: "Janeiro",
            2: "Fevereiro",
            3: "Março",
            4: "Abril",
            5: "Maio",
            6: "Junho",
            7: "Julho",
            8: "Agosto",
            9: "Setembro",
            10: "Outubro",
            11: "Novembro",
            12: "Dezembro"
        })
    )

    df_regular[
        "numero_dia_semana"
    ] = (
        df_regular[
            "data_aula"
        ]
        .dt.dayofweek
    )

    df_regular[
        "dia_semana"
    ] = (
        df_regular[
            "numero_dia_semana"
        ]
        .map({
            0: "Segunda",
            1: "Terça",
            2: "Quarta",
            3: "Quinta",
            4: "Sexta",
            5: "Sábado",
            6: "Domingo"
        })
    )

    df_regular[
        "ocorrencia_dia_mes"
    ] = (
        (
            (
                df_regular[
                    "data_aula"
                ]
                .dt.day
                - 1
            )
            // 7
        )
        + 1
    )

    frequencia_data_horario = (
        df_regular.groupby(
            [
                "data_aula",
                "ano",
                "mes_numero",
                "mes",
                "numero_dia_semana",
                "dia_semana",
                "ocorrencia_dia_mes",
                "horario_aula"
            ]
        )
        .agg(
            presencas=(
                "aluno_id",
                "size"
            )
        )
        .reset_index()
        .sort_values(
            [
                "data_aula",
                "horario_aula"
            ]
        )
    )

    media_historica_horario = (
        frequencia_data_horario
        .groupby(
            "horario_aula"
        )
        .agg(
            dias_observados=(
                "data_aula",
                "nunique"
            ),
            media_presencas=(
                "presencas",
                "mean"
            ),
            mediana_presencas=(
                "presencas",
                "median"
            ),
            minimo=(
                "presencas",
                "min"
            ),
            maximo=(
                "presencas",
                "max"
            )
        )
        .reset_index()
    )

    media_historica_horario[
        "media_presencas"
    ] = (
        media_historica_horario[
            "media_presencas"
        ]
        .round(2)
    )

    media_mensal_horario = (
        frequencia_data_horario
        .groupby(
            [
                "ano",
                "mes_numero",
                "mes",
                "horario_aula"
            ]
        )
        .agg(
            dias_observados=(
                "data_aula",
                "nunique"
            ),
            total_presencas=(
                "presencas",
                "sum"
            ),
            media_presencas=(
                "presencas",
                "mean"
            ),
            mediana_presencas=(
                "presencas",
                "median"
            )
        )
        .reset_index()
        .sort_values(
            [
                "ano",
                "mes_numero",
                "horario_aula"
            ]
        )
    )

    media_mensal_horario[
        "media_presencas"
    ] = (
        media_mensal_horario[
            "media_presencas"
        ]
        .round(2)
    )

    media_dia_horario = (
        frequencia_data_horario
        .groupby(
            [
                "numero_dia_semana",
                "dia_semana",
                "horario_aula"
            ]
        )
        .agg(
            dias_observados=(
                "data_aula",
                "nunique"
            ),
            media_presencas=(
                "presencas",
                "mean"
            ),
            mediana_presencas=(
                "presencas",
                "median"
            ),
            minimo=(
                "presencas",
                "min"
            ),
            maximo=(
                "presencas",
                "max"
            )
        )
        .reset_index()
        .sort_values(
            [
                "numero_dia_semana",
                "horario_aula"
            ]
        )
    )

    media_dia_horario[
        "media_presencas"
    ] = (
        media_dia_horario[
            "media_presencas"
        ]
        .round(2)
    )

    media_mes_dia_horario = (
        frequencia_data_horario
        .groupby(
            [
                "ano",
                "mes_numero",
                "mes",
                "numero_dia_semana",
                "dia_semana",
                "horario_aula"
            ]
        )
        .agg(
            dias_observados=(
                "data_aula",
                "nunique"
            ),
            media_presencas=(
                "presencas",
                "mean"
            ),
            mediana_presencas=(
                "presencas",
                "median"
            ),
            total_presencas=(
                "presencas",
                "sum"
            )
        )
        .reset_index()
        .sort_values(
            [
                "ano",
                "mes_numero",
                "numero_dia_semana",
                "horario_aula"
            ]
        )
    )

    media_mes_dia_horario[
        "media_presencas"
    ] = (
        media_mes_dia_horario[
            "media_presencas"
        ]
        .round(2)
    )

    comparacao_ocorrencia = (
        frequencia_data_horario[
            [
                "data_aula",
                "ano",
                "mes_numero",
                "mes",
                "numero_dia_semana",
                "dia_semana",
                "ocorrencia_dia_mes",
                "horario_aula",
                "presencas"
            ]
        ]
        .sort_values(
            [
                "mes_numero",
                "numero_dia_semana",
                "ocorrencia_dia_mes",
                "horario_aula",
                "ano"
            ]
        )
    )

    resumo_todos.to_csv(
        PASTA_SAIDA / "01_todos_horarios.csv",
        index=False,
        encoding="utf-8-sig"
    )

    resumo_regular.to_csv(
        PASTA_SAIDA / "02_horarios_regulares.csv",
        index=False,
        encoding="utf-8-sig"
    )

    frequencia_data_horario.to_csv(
        PASTA_SAIDA / "03_frequencia_data_horario.csv",
        index=False,
        encoding="utf-8-sig",
        date_format="%Y-%m-%d"
    )

    media_historica_horario.to_csv(
        PASTA_SAIDA / "04_media_historica_horario.csv",
        index=False,
        encoding="utf-8-sig"
    )

    media_mensal_horario.to_csv(
        PASTA_SAIDA / "05_media_mensal_horario.csv",
        index=False,
        encoding="utf-8-sig"
    )

    media_dia_horario.to_csv(
        PASTA_SAIDA / "06_media_dia_semana_horario.csv",
        index=False,
        encoding="utf-8-sig"
    )

    media_mes_dia_horario.to_csv(
        PASTA_SAIDA / "07_media_mes_dia_horario.csv",
        index=False,
        encoding="utf-8-sig"
    )

    comparacao_ocorrencia.to_csv(
        PASTA_SAIDA / "08_comparacao_ocorrencia_dia.csv",
        index=False,
        encoding="utf-8-sig",
        date_format="%Y-%m-%d"
    )

    print()

    print("=" * 80)

    print("DIAGNÓSTICO FINALIZADO")

    print("=" * 80)

    print(
        f"Registros RAW: "
        f"{len(df):,}"
    )

    print(
        f"Registros em horários regulares: "
        f"{len(df_regular):,}"
    )

    print(
        f"Registros excluídos como especiais/Open Box: "
        f"{len(df) - len(df_regular):,}"
    )

    print(
        f"Datas analisadas: "
        f"{df_regular['data_aula'].nunique():,}"
    )

    print(
        f"Horários regulares encontrados: "
        f"{df_regular['horario_aula'].nunique():,}"
    )

    print()

    print("Arquivos criados:")

    print("01_todos_horarios.csv")

    print("02_horarios_regulares.csv")

    print("03_frequencia_data_horario.csv")

    print("04_media_historica_horario.csv")

    print("05_media_mensal_horario.csv")

    print("06_media_dia_semana_horario.csv")

    print("07_media_mes_dia_horario.csv")

    print("08_comparacao_ocorrencia_dia.csv")

    print("=" * 80)

if __name__ == "__main__":
    main()
