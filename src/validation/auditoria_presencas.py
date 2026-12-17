"""Lotus CT Analytics — versão pública. Resultados locais não devem ser publicados."""
import argparse
from pathlib import Path
import pandas as pd



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entrada", type=Path, required=True)
    parser.add_argument("--saida", type=Path, default=Path(__file__).resolve().parents[2] / "data" / "trusted" / "auditoria")
    args = parser.parse_args()
    ARQUIVO = ARQUIVO_ENTRADA = args.entrada
    PASTA_SAIDA = args.saida
    PASTA_SAIDA.mkdir(parents=True, exist_ok=True)
    print("=" * 70)

    print("AUDITORIA DA BASE DE PRESENÇAS")

    print("=" * 70)

    df = pd.read_csv(
        ARQUIVO_ENTRADA,
        dtype={
            "aluno_id": "string"
        }
    )

    print()

    print(
        f"Registros carregados: "
        f"{len(df):,}"
    )

    df["data_aula"] = pd.to_datetime(
        df["data_aula"],
        format="%d/%m/%Y",
        errors="coerce"
    )

    df["checkin"] = pd.to_datetime(
        df["checkin"],
        format="%d/%m/%Y %H:%M",
        errors="coerce"
    )

    df["aluno_id"] = (
        df["aluno_id"]
        .astype("string")
        .str.strip()
    )

    df["aluno"] = (
        df["aluno"]
        .astype("string")
        .str.strip()
    )

    df["coach"] = (
        df["coach"]
        .astype("string")
        .str.strip()
    )

    df["programa"] = (
        df["programa"]
        .astype("string")
        .str.strip()
    )

    df["origem"] = (
        df["origem"]
        .astype("string")
        .str.strip()
    )

    total_registros = len(df)
    if not total_registros:
        raise ValueError("Base vazia.")

    alunos_unicos = (
        df["aluno_id"]
        .nunique(
            dropna=True
        )
    )

    data_min = (
        df["data_aula"]
        .min()
    )

    data_max = (
        df["data_aula"]
        .max()
    )

    dias_com_presenca = (
        df["data_aula"]
        .nunique()
    )

    coaches_unicos = (
        df["coach"]
        .nunique(
            dropna=True
        )
    )

    programas_unicos = (
        df["programa"]
        .nunique(
            dropna=True
        )
    )

    resumo_nulos = pd.DataFrame({
        "coluna": df.columns,
        "qtd_nulos": [
            df[coluna]
            .isna()
            .sum()
            for coluna in df.columns
        ]
    })

    resumo_nulos[
        "percentual_nulos"
    ] = (
        resumo_nulos[
            "qtd_nulos"
        ]
        / total_registros
        * 100
    ).round(2)

    duplicados_exatos = (
        df[
            df.duplicated(
                keep=False
            )
        ]
        .copy()
    )

    qtd_duplicados_exatos = (
        df.duplicated()
        .sum()
    )

    chave_presenca = [
        "data_aula",
        "aluno_id",
        "horario_aula"
    ]

    duplicados_presenca = (
        df[
            df.duplicated(
                subset=chave_presenca,
                keep=False
            )
        ]
        .sort_values(
            chave_presenca
        )
        .copy()
    )

    aulas_por_aluno_dia = (
        df.groupby(
            [
                "data_aula",
                "aluno_id"
            ]
        )
        .size()
        .reset_index(
            name="qtd_aulas"
        )
    )

    multiplas_aulas = (
        aulas_por_aluno_dia[
            aulas_por_aluno_dia[
                "qtd_aulas"
            ] > 1
        ]
        .sort_values(
            "qtd_aulas",
            ascending=False
        )
    )

    nomes_por_id = (
        df.groupby(
            "aluno_id"
        )["aluno"]
        .nunique()
        .reset_index(
            name="qtd_nomes"
        )
    )

    ids_multiplos_nomes = (
        nomes_por_id[
            nomes_por_id[
                "qtd_nomes"
            ] > 1
        ]
    )

    if not ids_multiplos_nomes.empty:

        detalhes_ids_multiplos_nomes = (
            df[
                df["aluno_id"]
                .isin(
                    ids_multiplos_nomes[
                        "aluno_id"
                    ]
                )
            ][
                [
                    "aluno_id",
                    "aluno"
                ]
            ]
            .drop_duplicates()
            .sort_values(
                [
                    "aluno_id",
                    "aluno"
                ]
            )
        )

    else:

        detalhes_ids_multiplos_nomes = (
            pd.DataFrame(
                columns=[
                    "aluno_id",
                    "aluno"
                ]
            )
        )

    ids_por_nome = (
        df.groupby(
            "aluno"
        )["aluno_id"]
        .nunique()
        .reset_index(
            name="qtd_ids"
        )
    )

    nomes_multiplos_ids = (
        ids_por_nome[
            ids_por_nome[
                "qtd_ids"
            ] > 1
        ]
    )

    if not nomes_multiplos_ids.empty:

        detalhes_nomes_multiplos_ids = (
            df[
                df["aluno"]
                .isin(
                    nomes_multiplos_ids[
                        "aluno"
                    ]
                )
            ][
                [
                    "aluno",
                    "aluno_id"
                ]
            ]
            .drop_duplicates()
            .sort_values(
                [
                    "aluno",
                    "aluno_id"
                ]
            )
        )

    else:

        detalhes_nomes_multiplos_ids = (
            pd.DataFrame(
                columns=[
                    "aluno",
                    "aluno_id"
                ]
            )
        )

    df[
        "data_checkin"
    ] = (
        df["checkin"]
        .dt.normalize()
    )

    df[
        "checkin_pos_aula"
    ] = (
        df["data_checkin"]
        > df["data_aula"]
    )

    checkins_posteriores = (
        df[
            df[
                "checkin_pos_aula"
            ]
            == True
        ]
        .copy()
    )

    df[
        "dias_antecedencia_checkin"
    ] = (
        df["data_aula"]
        - df["data_checkin"]
    ).dt.days

    antecedencia_negativa = (
        df[
            df[
                "dias_antecedencia_checkin"
            ] < 0
        ]
        .copy()
    )

    distribuicao_status = (
        df["status"]
        .value_counts(
            dropna=False
        )
        .rename_axis(
            "status"
        )
        .reset_index(
            name="qtd_registros"
        )
    )

    distribuicao_status[
        "percentual"
    ] = (
        distribuicao_status[
            "qtd_registros"
        ]
        / total_registros
        * 100
    ).round(2)

    distribuicao_origem = (
        df["origem"]
        .value_counts(
            dropna=False
        )
        .rename_axis(
            "origem"
        )
        .reset_index(
            name="qtd_registros"
        )
    )

    distribuicao_origem[
        "percentual"
    ] = (
        distribuicao_origem[
            "qtd_registros"
        ]
        / total_registros
        * 100
    ).round(2)

    distribuicao_coach = (
        df["coach"]
        .value_counts(
            dropna=False
        )
        .rename_axis(
            "coach"
        )
        .reset_index(
            name="qtd_presencas"
        )
    )

    distribuicao_horario = (
        df["horario_aula"]
        .value_counts(
            dropna=False
        )
        .rename_axis(
            "horario_aula"
        )
        .reset_index(
            name="qtd_presencas"
        )
    )

    distribuicao_programa = (
        df["programa"]
        .value_counts(
            dropna=False
        )
        .rename_axis(
            "programa"
        )
        .reset_index(
            name="qtd_presencas"
        )
    )

    presencas_por_dia = (
        df.groupby(
            "data_aula"
        )
        .size()
        .reset_index(
            name="qtd_presencas"
        )
        .sort_values(
            "data_aula"
        )
    )

    dias_semana = {
        0: "Segunda",
        1: "Terça",
        2: "Quarta",
        3: "Quinta",
        4: "Sexta",
        5: "Sábado",
        6: "Domingo"
    }

    df[
        "numero_dia_semana"
    ] = (
        df["data_aula"]
        .dt.dayofweek
    )

    df[
        "dia_semana"
    ] = (
        df[
            "numero_dia_semana"
        ]
        .map(
            dias_semana
        )
    )

    presencas_dia_semana = (
        df.groupby(
            [
                "numero_dia_semana",
                "dia_semana"
            ]
        )
        .size()
        .reset_index(
            name="qtd_presencas"
        )
        .sort_values(
            "numero_dia_semana"
        )
    )

    presencas_data_semana = (
        df.groupby(
            [
                "data_aula",
                "numero_dia_semana",
                "dia_semana"
            ]
        )
        .size()
        .reset_index(
            name="qtd_presencas"
        )
    )

    media_dia_semana = (
        presencas_data_semana
        .groupby(
            [
                "numero_dia_semana",
                "dia_semana"
            ]
        )["qtd_presencas"]
        .agg(
            dias_analisados="count",
            media_presencas="mean",
            mediana_presencas="median",
            minimo="min",
            maximo="max"
        )
        .reset_index()
        .sort_values(
            "numero_dia_semana"
        )
    )

    media_dia_semana[
        "media_presencas"
    ] = (
        media_dia_semana[
            "media_presencas"
        ]
        .round(2)
    )

    frequencia_aluno = (
        df.groupby(
            [
                "aluno_id",
                "aluno"
            ]
        )
        .size()
        .reset_index(
            name="qtd_presencas"
        )
        .sort_values(
            "qtd_presencas",
            ascending=False
        )
    )

    historico_aluno = (
        df.groupby(
            [
                "aluno_id",
                "aluno"
            ]
        )
        .agg(
            primeira_presenca=(
                "data_aula",
                "min"
            ),
            ultima_presenca=(
                "data_aula",
                "max"
            ),
            qtd_presencas=(
                "data_aula",
                "size"
            )
        )
        .reset_index()
    )

    resumo_nulos.to_csv(
        PASTA_SAIDA /
        "01_resumo_nulos.csv",
        index=False,
        encoding="utf-8-sig"
    )

    distribuicao_status.to_csv(
        PASTA_SAIDA /
        "08_distribuicao_status.csv",
        index=False,
        encoding="utf-8-sig"
    )

    distribuicao_origem.to_csv(
        PASTA_SAIDA /
        "09_distribuicao_origem.csv",
        index=False,
        encoding="utf-8-sig"
    )

    distribuicao_horario.to_csv(
        PASTA_SAIDA /
        "11_distribuicao_horario.csv",
        index=False,
        encoding="utf-8-sig"
    )

    distribuicao_programa.to_csv(
        PASTA_SAIDA /
        "12_distribuicao_programa.csv",
        index=False,
        encoding="utf-8-sig"
    )

    presencas_por_dia.to_csv(
        PASTA_SAIDA /
        "13_presencas_por_dia.csv",
        index=False,
        encoding="utf-8-sig"
    )

    presencas_dia_semana.to_csv(
        PASTA_SAIDA /
        "14_presencas_dia_semana.csv",
        index=False,
        encoding="utf-8-sig"
    )

    media_dia_semana.to_csv(
        PASTA_SAIDA /
        "15_media_dia_semana.csv",
        index=False,
        encoding="utf-8-sig"
    )

    relatorio = []

    relatorio.append(
        "AUDITORIA DA BASE DE PRESENÇAS"
    )

    relatorio.append(
        "=" * 60
    )

    relatorio.append(
        f"Total de registros: "
        f"{total_registros:,}"
    )

    relatorio.append(
        f"Alunos únicos: "
        f"{alunos_unicos:,}"
    )

    relatorio.append(
        f"Coaches únicos: "
        f"{coaches_unicos:,}"
    )

    relatorio.append(
        f"Programas únicos: "
        f"{programas_unicos:,}"
    )

    relatorio.append(
        f"Dias com presença: "
        f"{dias_com_presenca:,}"
    )

    relatorio.append(
        f"Primeira data: "
        f"{data_min.strftime('%d/%m/%Y') if pd.notna(data_min) else 'N/A'}"
    )

    relatorio.append(
        f"Última data: "
        f"{data_max.strftime('%d/%m/%Y') if pd.notna(data_max) else 'N/A'}"
    )

    relatorio.append(
        ""
    )

    relatorio.append(
        "QUALIDADE"
    )

    relatorio.append(
        "-" * 60
    )

    relatorio.append(
        f"Duplicados exatos: "
        f"{qtd_duplicados_exatos:,}"
    )

    relatorio.append(
        f"Possíveis duplicidades de presença: "
        f"{len(duplicados_presenca):,}"
    )

    relatorio.append(
        f"Aluno/dia com múltiplas aulas: "
        f"{len(multiplas_aulas):,}"
    )

    relatorio.append(
        f"IDs associados a múltiplos nomes: "
        f"{len(ids_multiplos_nomes):,}"
    )

    relatorio.append(
        f"Nomes associados a múltiplos IDs: "
        f"{len(nomes_multiplos_ids):,}"
    )

    relatorio.append(
        f"Check-ins posteriores à data da aula: "
        f"{len(checkins_posteriores):,}"
    )

    relatorio.append(
        ""
    )

    relatorio.append(
        "IMPORTANTE"
    )

    relatorio.append(
        "-" * 60
    )

    relatorio.append(
        "Dias sem programa não estão presentes "
        "na tabela fato e não devem ser tratados "
        "como dias de frequência zero."
    )

    relatorio.append(
        ""
    )

    relatorio.append(
        "Nenhum tratamento ou exclusão foi "
        "realizado automaticamente nesta auditoria."
    )

    texto_relatorio = "\n".join(
        relatorio
    )

    Path(
        PASTA_SAIDA /
        "00_relatorio_auditoria.txt"
    ).write_text(
        texto_relatorio,
        encoding="utf-8"
    )

    print()

    print(texto_relatorio)

    print()

    print("=" * 70)

    print(
        f"Arquivos de auditoria criados em: "
        f"{PASTA_SAIDA.resolve()}"
    )

    print("=" * 70)

if __name__ == "__main__":
    main()
