"""Gera uma matriz semanal de periodização com conteúdo demonstrativo.

Os exemplos são marcadores de preenchimento, não prescrições de treino.
Execute com --semana AAAA-MM-DD (segunda-feira).
"""
import argparse
from datetime import date
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
DIAS = ('Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado')


def criar_planilha_modelo_matriz(semana: date, diretorio: Path, sobrescrever=False):
    """Cria o arquivo Excel no formato de entrada do ETL de treinos."""
    if semana.weekday() != 0:
        raise ValueError('A data inicial deve ser uma segunda-feira.')
    diretorio = Path(diretorio)
    diretorio.mkdir(parents=True, exist_ok=True)
    destino = diretorio / f'{semana.isoformat()}_treino_lotus.xlsx'
    if destino.exists() and not sobrescrever:
        raise FileExistsError('Arquivo já existe. Use --sobrescrever se necessário.')
    dados = []
    for dia in DIAS:
        dados.append({
            'Dia_Semana': dia,
            'Warm_Up': 'Exemplo: aquecimento',
            'Skill': 'Exemplo: técnica',
            'Strength': 'Exemplo: bloco de força',
            'Wod': 'Exemplo: bloco principal',
            'Accessory': 'Exemplo: trabalho complementar',
            'Objetivo': 'Exemplo: objetivo da sessão',
        })
    pd.DataFrame(dados).to_excel(destino, index=False, engine='openpyxl')
    return destino


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--semana', required=True, type=date.fromisoformat)
    parser.add_argument('--saida', type=Path, default=BASE_DIR / 'data' / 'raw' / 'treinos')
    parser.add_argument('--sobrescrever', action='store_true')
    args = parser.parse_args()
    try:
        destino = criar_planilha_modelo_matriz(args.semana, args.saida, args.sobrescrever)
    except (ValueError, FileExistsError) as erro:
        parser.error(str(erro))
    print(f'Planilha demonstrativa criada: {destino}')


if __name__ == '__main__':
    main()
