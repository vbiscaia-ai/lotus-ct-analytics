"""Normaliza exportações JSON autorizadas de ocupação, sem autenticação ou rede.
Cada arquivo de entrada deve ter nome YYYY-MM-DD.json.
"""
import argparse
import json
from pathlib import Path
from datetime import date
import pandas as pd

COLUNAS = [
    "data_aula",
    "programa",
    "programa_id",
    "hour_id",
    "hora_inicio",
    "hora_fim",
    "horario_aula",
    "capacidade",
    "ocupacao",
    "taxa_ocupacao"
]

def localizar_turmas(objeto):

    encontrados = []

    if isinstance(
        objeto,
        dict
    ):

        chaves = set(
            objeto.keys()
        )

        # Estrutura identificada no endpoint do dashboard
        if (
            "program" in chaves
            and "startTime" in chaves
            and "endTime" in chaves
            and "capacity" in chaves
            and "quorum" in chaves
        ):

            encontrados.append(
                objeto
            )

        for valor in objeto.values():

            encontrados.extend(
                localizar_turmas(
                    valor
                )
            )

    elif isinstance(
        objeto,
        list
    ):

        for item in objeto:

            encontrados.extend(
                localizar_turmas(
                    item
                )
            )

    return encontrados

def transformar_json(
    dados_json,
    data_aula
):

    turmas = localizar_turmas(
        dados_json
    )

    registros = []

    for turma in turmas:

        programa = turma.get(
            "program"
        )

        programa_id = turma.get(
            "programId"
        )

        hour_id = turma.get(
            "hourId"
        )

        hora_inicio = turma.get(
            "startTime"
        )

        hora_fim = turma.get(
            "endTime"
        )

        capacidade = turma.get(
            "capacity"
        )

        ocupacao = turma.get(
            "quorum"
        )

        # ----------------------------------------------------
        # HORÁRIO
        # ----------------------------------------------------

        if hora_inicio is not None:

            hora_inicio = str(
                hora_inicio
            )[:5]

        if hora_fim is not None:

            hora_fim = str(
                hora_fim
            )[:5]

        horario_aula = None

        if (
            hora_inicio
            and hora_fim
        ):

            horario_aula = (
                f"{hora_inicio} - "
                f"{hora_fim}"
            )

        # ----------------------------------------------------
        # CAPACIDADE
        # ----------------------------------------------------

        try:

            capacidade = int(
                capacidade
            )

        except (
            TypeError,
            ValueError
        ):

            capacidade = None

        # ----------------------------------------------------
        # OCUPAÇÃO
        # ----------------------------------------------------

        try:

            ocupacao = int(
                ocupacao
            )

        except (
            TypeError,
            ValueError
        ):

            ocupacao = None

        # ----------------------------------------------------
        # TAXA DE OCUPAÇÃO
        # ----------------------------------------------------

        taxa_ocupacao = None

        if (
            capacidade is not None
            and ocupacao is not None
            and capacidade > 0
        ):

            taxa_ocupacao = round(
                (
                    ocupacao
                    / capacidade
                )
                * 100,
                2
            )

        registros.append(
            {
                "data_aula":
                    data_aula,

                "programa":
                    programa,

                "programa_id":
                    programa_id,

                "hour_id":
                    hour_id,

                "hora_inicio":
                    hora_inicio,

                "hora_fim":
                    hora_fim,

                "horario_aula":
                    horario_aula,

                "capacidade":
                    capacidade,

                "ocupacao":
                    ocupacao,

                "taxa_ocupacao":
                    taxa_ocupacao
            }
        )

    return pd.DataFrame(
        registros,
        columns=COLUNAS
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entrada", type=Path, required=True)
    parser.add_argument("--saida", type=Path, default=Path(__file__).resolve().parents[2] / "data" / "raw" / "ocupacao")
    parser.add_argument("--inicio", type=date.fromisoformat)
    parser.add_argument("--fim", type=date.fromisoformat)
    args = parser.parse_args()
    if args.inicio and args.fim and args.inicio > args.fim:
        parser.error("Intervalo inválido")
    frames, controle = [], []
    for arquivo in sorted(args.entrada.glob("*.json")):
        try:
            dia = date.fromisoformat(arquivo.stem)
        except ValueError:
            continue
        if (args.inicio and dia < args.inicio) or (args.fim and dia > args.fim):
            continue
        try:
            dados = json.loads(arquivo.read_text(encoding="utf-8-sig"))
            df = transformar_json(dados, dia.isoformat())
            frames.append(df)
            controle.append((dia.isoformat(), "SEM_REGISTROS" if df.empty else "OK", len(df)))
        except (ValueError, OSError, TypeError):
            controle.append((dia.isoformat(), "ERRO", 0))
    if not controle:
        parser.error("Nenhuma exportação diária encontrada no intervalo")
    raw = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(columns=COLUNAS)
    raw["programa"] = raw["programa"].astype("string").str.strip().str.upper()
    args.saida.mkdir(parents=True, exist_ok=True)
    for nome, base in [("raw", raw), ("crossfit", raw[raw.programa == "CROSSFIT"]), ("open_box", raw[raw.programa == "OPEN BOX"])]:
        base.to_csv(args.saida / f"ocupacao_{nome}.csv", index=False, encoding="utf-8-sig")
    pd.DataFrame(controle, columns=["data_aula", "status", "qtd_turmas"]).to_csv(args.saida / "controle_datas_ocupacao.csv", index=False)
    print("Registros:", len(raw), "| Duplicados potenciais:", raw.duplicated(["data_aula", "programa_id", "hour_id"]).sum())
    if any(status == "ERRO" for _, status, _ in controle):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
