"""Relatório exploratório das planilhas consolidadas pelo ETL Lotus CT.

Os resultados são agregados; os arquivos de entrada devem permanecer privados.
"""
import argparse
import re
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]


def coluna(df, nome):
    return next((c for c in df.columns if str(c).strip().casefold() == nome.casefold()), None)


def analisar_dados_lotus(pasta_processada, escala_ocupacao='percentual'):
    pasta = Path(pasta_processada)
    treinos, checkins, ocupacao = [pd.read_excel(pasta / nome) for nome in (
        'Dimensao_Treinos_Final_Unificada.xlsx',
        'Fato_Checkin_Unificada.xlsx',
        'Fato_Ocupacao_Unificada.xlsx',
    )]
    print('RELATÓRIO ANALÍTICO - LOTUS CT')
    print(f'Registros de dias de treino planejados: {len(treinos)}')
    wod = coluna(treinos, 'WOD')
    if wod is not None:
        texto = ' '.join(treinos[wod].dropna().astype(str)).casefold()
        for nome, padrao in [('Clean', r'\bclean\b'), ('Snatch', r'\bsnatch\b'),
                             ('Run/Corrida', r'\b(?:run|corrida)\b')]:
            print(f'Menções de {nome}: {len(re.findall(padrao, texto))}')
    else:
        print('Coluna WOD ausente; análise de movimentos indisponível.')
    print(f'Registros de check-in: {len(checkins)}')
    cliente = coluna(checkins, 'Cliente')
    if cliente is not None:
        nomes = checkins[cliente].astype('string').str.strip().replace('', pd.NA)
        print(f'Clientes distintos por nome (aproximação): {nomes.nunique()}')
    else:
        print('Coluna Cliente ausente; contagem indisponível.')
    programa = coluna(checkins, 'Programa')
    if programa is not None:
        print('Programas com mais registros:')
        print(checkins[programa].value_counts().head(3).to_string())
    taxa = coluna(ocupacao, 'Taxa_Ocupacao')
    if taxa is not None:
        texto = ocupacao[taxa].astype('string').str.strip()
        explicito = texto.str.endswith('%', na=False)
        valores = pd.to_numeric(texto.str.replace('%', '', regex=False).str.strip().str.replace(',', '.', regex=False), errors='coerce')
        if escala_ocupacao == 'fracao':
            valores = valores.where(explicito, valores * 100)
        valores = valores.where(valores >= 0).replace(float('inf'), float('nan'))
        print(f'Taxas válidas: {valores.count()}/{len(ocupacao)}')
        if valores.notna().any():
            print(f'Média simples da taxa de ocupação: {valores.mean():.2f}%')
        else:
            print('Taxa de ocupação indisponível.')
    else:
        print('Coluna Taxa_Ocupacao ausente; análise indisponível.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input-dir', type=Path, default=BASE_DIR / 'data' / 'trusted')
    parser.add_argument('--escala-ocupacao', choices=['percentual', 'fracao'], default='percentual', help='Escala dos valores sem símbolo %%: 50 ou 0.5, respectivamente.')
    args = parser.parse_args()
    try:
        analisar_dados_lotus(args.input_dir, args.escala_ocupacao)
    except (OSError, ValueError, ImportError) as erro:
        parser.exit(1, f'Falha na leitura das planilhas ({type(erro).__name__}). Verifique os arquivos e dependências.\n')


if __name__ == '__main__':
    main()
