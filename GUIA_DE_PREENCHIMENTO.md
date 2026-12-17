# Guia de preenchimento

Extraia a pasta em um novo local. Copie os arquivos, não mova os originais.

| Arquivo ou tipo | Destino |
|---|---|
| Scripts de coleta Tecnofit | src/extraction/ |
| etl_ocupacao_checkin.py e outros ETLs | src/transformation/ |
| Auditorias e verificações | src/validation/ |
| modelo.py e scripts de dimensões/fatos | src/modeling/ |
| analise.py e análises | src/analytics/ |
| Relatórios HTML de check-ins | data/raw/checkins/ |
| Relatórios de ocupação | data/raw/ocupacao/ |
| Planilhas e textos de periodização | data/raw/treinos/ |
| Bases intermediárias | data/trusted/ |
| base_powerbi_lotus.csv e fatos finais | data/gold/ |
| Tableau atualizado | dashboards/tableau/ |
| Imagens das três páginas | dashboards/screenshots/ |
| READMEs antigos | docs/historico/ |

Nomeie as imagens: 01-visao-geral.png, 02-diagnostico-sexta.png, 03-impacto-challenge.png.

Não copie ambientes virtuais. Revise caminhos relativos, imports, dependências e credenciais nos scripts. A classificação acima é proposta, não auditoria dos arquivos. O .gitignore reduz riscos, mas não remove arquivos já rastreados nem garante ausência de segredos. Antes de publicar, confira `git status --short` e `git diff --cached` e revise cada arquivo. Não faça upload manual da pasta inteira pelo navegador, pois isso pode ignorar as proteções do .gitignore. Publique apenas conteúdo autorizado. O requirements.txt é preliminar e precisa ser conferido com os scripts reais.
