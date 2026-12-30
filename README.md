# 📊 Lotus CT Analytics

### Data Engineering | Business Intelligence | Sports Management

Projeto de inteligência de negócios aplicado à gestão de centros de treinamento, desenvolvido a partir de dados de uma operação real.

O Lotus CT Analytics integra engenharia de dados, análise de indicadores, visualização de informações e conhecimento de negócio para apoiar decisões estratégicas e operacionais no mercado fitness.

![Status](https://img.shields.io/badge/Status-V1.0%20Publicada-success)
![Version](https://img.shields.io/badge/Version-1.0-blue)
![Python](https://img.shields.io/badge/Python-3.x-3776AB)
![Tableau](https://img.shields.io/badge/BI-Tableau-orange)
![Domain](https://img.shields.io/badge/Domain-Sports%20Analytics-green)

## 🌐 Dashboard Interativo

[![Tableau Public](https://img.shields.io/badge/Tableau%20Public-Acessar%20Dashboard-E97627?style=for-the-badge&logo=tableau&logoColor=white)](https://public.tableau.com/app/profile/victor.biscaia/viz/DashBoardLotusCT/01VisoGeral)

Explore os três dashboards interativos:

- Visão Geral — Performance Operacional.
- Friday Gap — Diagnóstico de Sexta-feira.
- Impacto Lotus Challenge.

### Resumo Executivo

| Indicador | Resultado |
|---|---:|
| Aulas analisadas | 4.235 |
| Check-ins | 16.545 |
| Média geral por aula | 3,91 |
| Friday Gap | -19,72% |
| Agravamento do Friday Gap entre 2025 e 2026 | -20,05 p.p. |
| Crescimento da frequência por quarta-feira pós-Challenge | +11,59% |
| Crescimento da frequência às 19h pós-Challenge | +43,47% |

A análise identificou oportunidades na grade de sexta-feira e crescimento de frequência no período posterior ao Lotus Challenge, sem atribuir causalidade à intervenção.

**Entregáveis:** três dashboards interativos publicados no Tableau Public, sete scripts Python demonstrativos e documentação de metodologia e governança.

---

## 🎯 1. Contexto e Objetivo

Centros de treinamento produzem diariamente um grande volume de dados relacionados à frequência, ocupação, programação de treinamentos e comportamento dos alunos.

Entretanto, esses dados nem sempre são transformados em informações estratégicas para a gestão.

O Lotus CT Analytics nasce com a proposta de utilizar dados para responder questões reais de negócio:

- Quais dias e horários apresentam maior demanda?
- Quais turmas apresentam baixa frequência?
- Como a frequência evolui ao longo do tempo?
- Como a programação dos treinamentos se relaciona com a adesão dos alunos?
- Quais intervenções apresentam resultados positivos?
- Qual é o custo operacional de cada aula?
- Como otimizar a grade de horários?
- Como melhorar o engajamento e a retenção dos alunos?

Mais do que desenvolver dashboards, o objetivo é construir uma metodologia de gestão orientada por dados.

---

## 📌 2. Escopo Atual — V1.0

A primeira entrega analítica contempla o estudo da frequência e da performance operacional do Lotus CT.

**Período analisado:** 2 de janeiro de 2025 a 30 de setembro de 2026.

**Cobertura:** 4.235 aulas e 16.545 check-ins.

As comparações entre 2025 e 2026 consideram os períodos disponíveis na base, sendo 2026 um ano com cobertura parcial até setembro.

| Indicador | Resultado |
|---|---:|
| Total de check-ins | 16.545 |
| Total de aulas | 4.235 |
| Média geral de alunos por aula | 3,91 |
| Média de segunda a quinta-feira | 3,94 |
| Média de sexta-feira | 3,16 |
| Friday Gap | -19,72% |
| Média de alunos por aula aos domingos | 8,15 |

Os indicadores representam o recorte histórico disponível na V1.0.

A metodologia do Friday Gap foi revisada antes da publicação, garantindo que o grupo de referência considere exclusivamente as aulas de segunda a quinta-feira.

---

## 🏗️ 3. Engenharia de Dados — Pipeline ETL

A primeira etapa do projeto consistiu no desenvolvimento de um pipeline de ETL (Extract, Transform, Load) em Python, voltado à consolidação de dados provenientes de diferentes fontes.

### 3.1 Extração de Dados

Fontes utilizadas:

- Relatórios de check-ins do Tecnofit.
- Relatórios de ocupação.
- Planilhas Excel.
- Arquivos HTML.
- Arquivos de texto e Markdown.
- Registros históricos de programação dos treinamentos.

### 3.2 Processamento de Check-ins

Processamento e consolidação dos registros históricos de frequência dos alunos.

Principais atividades:

- Leitura de relatórios HTML.
- Extração de registros utilizando BeautifulSoup.
- Padronização de datas e horários.
- Consolidação de arquivos históricos.
- Tratamento de inconsistências.
- Preparação das bases para análise de frequência.
- Verificação de integridade dos registros.

### 3.3 Processamento de Ocupação

Tratamento dos relatórios operacionais para análise da demanda por dia e horário.

Objetivos:

- Identificar horários de maior e menor frequência.
- Avaliar a distribuição da demanda.
- Monitorar a utilização da grade de aulas.
- Identificar oportunidades de otimização operacional.
- Preparar indicadores para futuras análises financeiras.

### 3.4 Processamento de Treinos

Estruturação dos registros históricos de programação e periodização.

Blocos considerados:

| Bloco | Descrição |
|---|---|
| Warm-up | Aquecimento e preparação |
| Skill | Desenvolvimento técnico |
| Strength | Desenvolvimento de força |
| WOD | Treinamento principal |
| Accessory | Trabalho complementar |
| Objective | Objetivo e foco da sessão |

O processamento utiliza arquivos Excel e formatos de texto.

A extração de arquivos não estruturados e a classificação dos estímulos ainda estão em desenvolvimento.

Essa etapa permitirá cruzar a programação dos treinamentos com os indicadores de frequência.

---

## 🔄 4. Arquitetura do Projeto

```mermaid
flowchart TD
    A[Fontes de Dados] --> B[Extração]
    B --> C[Tratamento e Padronização]
    C --> D[Consolidação]
    D --> E[Modelagem Analítica]
    E --> F[Indicadores de Negócio]
    F --> G[Dashboards Tableau]
    G --> H[Insights Operacionais]
    H --> I[Planejamento de Intervenções]
    I --> J[Monitoramento de Resultados]
    J -. Ciclo de melhoria contínua .-> A
```

### Camadas conceituais

| Camada | Responsabilidade |
|---|---|
| RAW | Preservação dos dados originais |
| TRUSTED | Tratamento e padronização |
| GOLD | Bases consolidadas para análise |
| Analytics | Indicadores e dashboards |
| Business | Insights e suporte à decisão |

A arquitetura representa a organização conceitual do fluxo de dados, incluindo etapas implementadas e etapas previstas para evolução do projeto.

---

## 🛠️ 5. Tecnologias Utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Engenharia e tratamento de dados |
| Pandas | Manipulação e consolidação de dados |
| BeautifulSoup | Extração de informações de arquivos HTML |
| Openpyxl | Processamento de arquivos Excel |
| Xlrd | Leitura de arquivos Excel legados |
| Regex | Identificação de padrões textuais |
| Tableau | Business Intelligence e visualização |
| Tableau Public | Publicação de dashboards interativos |
| Excel | Fontes de dados e validações |
| CSV | Armazenamento e integração de bases |
| Git e GitHub | Versionamento e documentação |

### Evolução da ferramenta de BI

O projeto foi inicialmente estruturado para integração com o Power BI.

Durante seu desenvolvimento, o Tableau passou a ser utilizado como ferramenta principal de visualização, exploração analítica e construção dos dashboards gerenciais.

A V1.0 foi publicada no Tableau Public, permitindo a exploração interativa dos indicadores.

---

## 📊 6. Business Intelligence — Dashboards

[**Acessar a versão interativa no Tableau Public**](https://public.tableau.com/app/profile/victor.biscaia/viz/DashBoardLotusCT/01VisoGeral)

### 6.1 Visão Geral | Performance Operacional

Dashboard executivo desenvolvido para apresentar os principais indicadores de frequência da operação.

![Visão Geral](dashboards/screenshots/01-visao-geral.png)

#### Indicadores analisados

- Total de check-ins.
- Total de aulas.
- Média geral de alunos por aula.
- Evolução mensal da frequência.
- Frequência por dia da semana.
- Evolução histórica do Friday Gap.

#### Principais insights

**Destaque de frequência — Domingo**

O domingo apresenta a maior média de alunos por aula, com 8,15 alunos.

Esse resultado direciona uma investigação mais aprofundada sobre a programação e a demanda dos finais de semana.

**Oportunidade operacional — Sexta-feira**

As sextas-feiras apresentam frequência média 19,72% inferior à média de segunda a quinta-feira.

Esse comportamento motivou o desenvolvimento de uma análise específica para investigar a redução de frequência.

---

### 6.2 Diagnóstico de Sexta | Frequência e Oportunidades

Análise direcionada à investigação da diferença de frequência entre as sextas-feiras e os demais dias úteis.

![Diagnóstico de Sexta](dashboards/screenshots/02-diagnostico-sexta.png)

#### Friday Gap

Indicador desenvolvido para mensurar a diferença percentual entre a média de alunos por aula das sextas-feiras e a média de segunda a quinta-feira.

```text
Friday Gap = (Média de Sexta / Média de Segunda a Quinta) - 1
```

Valores negativos indicam desempenho inferior das sextas-feiras em relação ao grupo de referência.

#### Regra de negócio

O grupo de referência considera exclusivamente as aulas realizadas de segunda a quinta-feira.

A frequência média é calculada pela divisão do total de check-ins pelo total de aulas do grupo analisado.

A metodologia foi revisada antes da publicação da V1.0 para excluir explicitamente sábados e domingos do grupo de referência, independentemente dos filtros aplicados nas visualizações.

Exemplo de campo calculado no Tableau:

```tableau
IF [dia_semana] IN ("SEG", "TER", "QUA", "QUI")
THEN [TOTAL DE CHECK-INS]
END
```

#### Resultados observados

| Indicador | Resultado |
|---|---:|
| Média SEG-QUI | 3,94 |
| Média de sexta-feira | 3,16 |
| Friday Gap geral | -19,72% |
| Friday Gap — 2025 | -10,73% |
| Friday Gap — 2026 | -30,78% |
| Variação do Friday Gap | -20,05 p.p. |
| Média às sextas, 19h — 2025 | 4,51 |
| Média às sextas, 19h — 2026 | 4,00 |
| Variação da frequência às 19h | -11,31% |

#### Principais insights

**Agravamento do Friday Gap**

A diferença de frequência entre as sextas-feiras e os demais dias úteis passou de -10,73% em 2025 para -30,78% em 2026.

O indicador apresentou uma deterioração de 20,05 pontos percentuais entre os períodos analisados.

**Oportunidade operacional — 19h**

Enquanto os demais dias úteis apresentaram crescimento na frequência das 19h, a sexta-feira registrou redução de 11,31%.

Esse comportamento evidencia uma oportunidade de investigação e intervenção na programação dos treinamentos.

#### Próximas ações

- Investigar a relação entre programação e frequência.
- Avaliar diferentes formatos de treinamento.
- Planejar intervenções específicas para as sextas-feiras.
- Monitorar os indicadores após a implementação das mudanças.

---

### 6.3 Impacto Lotus Challenge

Análise comparativa da frequência antes e depois da implantação do Lotus Challenge, iniciado em 15 de julho de 2026.

![Impacto Lotus Challenge](dashboards/screenshots/03-impacto-challenge.png)

O objetivo é investigar mudanças no comportamento da frequência após uma intervenção na programação dos treinamentos.

#### Resultados observados

| Indicador | Pré-Challenge | Challenge |
|---|---:|---:|
| Média de check-ins por quarta-feira | 27,36 | 30,53 |
| Média de alunos por aula | 3,41 | 4,65 |
| Média de alunos por aula às 19h | 8,54 | 12,25 |

#### Destaques

| Indicador | Variação |
|---|---:|
| Média de check-ins por quarta-feira | +11,59% |
| Média de alunos por aula | Aproximadamente +36,4% |
| Frequência às 19h | +43,47% |

#### Análise de comparabilidade

Durante o desenvolvimento da análise, foram identificadas alterações na grade de horários que poderiam distorcer os resultados.

Entre elas:

- Interrupção e posterior retomada da turma das 05h.
- Descontinuidade da turma das 08h.
- Diferenças na quantidade de aulas oferecidas entre os períodos.

Esses horários foram separados da comparação principal por horário, evitando interpretações inadequadas.

#### Principal insight

O período posterior à implantação do Lotus Challenge apresentou crescimento na frequência média das quartas-feiras.

O horário das 19h apresentou o maior crescimento absoluto de alunos por aula entre os horários comparáveis, passando de 8,54 para 12,25.

Os resultados representam associações observadas entre os períodos analisados. Não constituem, isoladamente, comprovação de causalidade.

#### Limitação técnica da V1.0

O KPI de crescimento geral do Challenge utiliza valores de referência fixos, correspondentes ao recorte histórico analisado.

A automatização desse indicador, permitindo seu recálculo a partir de novas bases e períodos, está prevista no roadmap da V1.1.

---

## 📐 7. Indicadores de Negócio

### Indicadores desenvolvidos

| KPI | Finalidade |
|---|---|
| Total de check-ins | Mensurar o volume de presenças |
| Total de aulas | Mensurar a oferta de aulas |
| Média de alunos por aula | Avaliar a frequência média |
| Frequência por dia da semana | Identificar padrões de demanda |
| Frequência por horário | Avaliar o comportamento da grade |
| Friday Gap | Comparar sexta-feira com segunda a quinta |
| Variação percentual | Comparar períodos |
| Variação em pontos percentuais | Avaliar mudanças entre indicadores percentuais |
| Frequência pré e pós-intervenção | Monitorar mudanças após ações operacionais |

### Indicadores previstos

| KPI | Finalidade |
|---|---|
| Taxa de ocupação | Avaliar a utilização da capacidade disponível |
| Custo por aula | Mensurar o custo operacional |
| Custo por presença | Avaliar a eficiência operacional |
| Taxa de retenção | Monitorar a permanência dos alunos |
| Churn | Monitorar a perda de clientes |
| Frequência individual | Avaliar padrões de engajamento |
| Frequência por tipo de treino | Investigar a relação entre programação e adesão |
| Rentabilidade por horário | Avaliar a viabilidade econômica das turmas |

---

## 🔍 8. Qualidade e Governança dos Dados

A confiabilidade dos indicadores é uma etapa fundamental do projeto.

### Validações realizadas

- Verificação da quantidade de aulas.
- Auditoria de duplicidade das chaves de aula.
- Identificação de aulas com zero check-ins.
- Verificação de alterações na grade.
- Separação de horários não comparáveis.
- Revisão dos cálculos de frequência média.
- Revisão da regra de negócio do Friday Gap.
- Exclusão explícita dos finais de semana do grupo de referência SEG-QUI.
- Revisão visual dos três dashboards antes da publicação.
- Conferência dos indicadores principais após as correções metodológicas.

### Validações em desenvolvimento

- Auditoria completa da cobertura histórica.
- Verificação da integridade das bases consolidadas.
- Validação de períodos equivalentes.
- Revisão das aulas sem registros de presença.
- Validação da execução integral do pipeline.
- Padronização do dicionário de dados.
- Monitoramento de inconsistências.
- Auditoria integral do extrato Hyper publicado.

### Premissas analíticas

- Ausência de uma aula na grade não equivale a uma aula com zero alunos.
- Check-ins representam presenças, não necessariamente alunos únicos.
- Alterações na oferta de aulas podem afetar os indicadores.
- Comparações históricas devem considerar a cobertura dos períodos.
- Correlação não implica causalidade.
- Decisões financeiras exigem informações adicionais de custos e receitas.
- Variações percentuais e diferenças em pontos percentuais representam conceitos distintos.

---

## 📂 9. Estrutura do Repositório

```text
lotus-ct-analytics/
├── README.md
├── GUIA_DE_PREENCHIMENTO.md
├── .gitignore
├── requirements.txt
├── assets/
├── src/
│   ├── extraction/
│   │   └── extrator_ocupacao.py
│   ├── transformation/
│   │   └── etl_ocupacao_checkin.py
│   ├── validation/
│   │   ├── auditoria_presencas.py
│   │   ├── diagnosticar_grade_historica.py
│   │   └── diagnosticar_horarios.py
│   ├── modeling/
│   │   └── modelo.py
│   └── analytics/
│       └── analise.py
├── data/
│   ├── raw/
│   │   ├── checkins/
│   │   ├── ocupacao/
│   │   └── treinos/
│   ├── trusted/
│   ├── gold/
│   └── sample/
├── dashboards/
│   ├── screenshots/
│   │   ├── 01-visao-geral.png
│   │   ├── 02-diagnostico-sexta.png
│   │   └── 03-impacto-challenge.png
│   └── tableau/
├── docs/
│   └── historico/
└── tests/
    └── README.md
```

Árvore resumida da estrutura existente (READMEs auxiliares omitidos).

As pastas de dados contêm apenas documentação nesta versão. `modelo.py` gera uma matriz de periodização, não um modelo dimensional.

---

## ⚙️ 10. Configuração do Ambiente

### Clonar o repositório

```bash
git clone https://github.com/vbiscaia-ai/lotus-ct-analytics.git

cd lotus-ct-analytics
```

### Criar um ambiente virtual

```bash
python -m venv .venv
```

### Ativar o ambiente virtual

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

### Instalar as dependências

```bash
pip install -r requirements.txt
```

### Pipeline ETL

O script principal de processamento é:

```bash
python src/transformation/etl_ocupacao_checkin.py
```

A execução completa depende da disponibilização das fontes de dados e da configuração dos diretórios utilizados pelo pipeline.

Por questões de privacidade, as bases operacionais originais não fazem parte do repositório GitHub.

A reprodução integral dos resultados dependerá de uma base demonstrativa ou anonimizada, prevista para uma etapa posterior.

### Nota de reprodução da versão pública

Os sete scripts publicados são uma seleção demonstrativa, não a reprodução integral dos dashboards históricos.

O extrator lê JSON local autorizado, sem sessão HTTP. O ETL aceita Excel de ocupação ou `ocupacao_raw.csv` e check-ins HTML.

Não misture exportações de ocupação sobrepostas.

Os diagnósticos de presença usam CSV histórico com esquema próprio, não a planilha de check-ins do ETL.

`modelo.py` gera uma matriz demonstrativa de treinos, não um modelo dimensional.

Dados brutos, relatórios locais e o workbook Tableau com extrato incorporado não são distribuídos diretamente neste repositório.

Exemplos de comandos, executados na raiz:

```bash
python src/modeling/modelo.py --semana 2026-06-22

python src/extraction/extrator_ocupacao.py --entrada data/raw/ocupacao

python src/transformation/etl_ocupacao_checkin.py

python src/analytics/analise.py

python src/validation/auditoria_presencas.py --entrada data/raw/checkins/presencas_historico_2025_2026.csv

python src/validation/diagnosticar_grade_historica.py --entrada data/raw/checkins/presencas_historico_2025_2026.csv

python src/validation/diagnosticar_horarios.py --entrada data/raw/checkins/presencas_historico_2025_2026.csv
```

Os comandos dependem de entradas privadas apropriadas. Não publicar saídas contendo dados pessoais.

Os resultados analíticos da V1.0 podem ser explorados diretamente no Tableau Public:

[**Acessar dashboards interativos**](https://public.tableau.com/app/profile/victor.biscaia/viz/DashBoardLotusCT/01VisoGeral)

---

## 🚀 11. Roadmap de Desenvolvimento

### Fase 01 — Engenharia de Dados

- [x] Extração de relatórios históricos.
- [x] Processamento de arquivos HTML.
- [x] Processamento de planilhas Excel.
- [x] Consolidação dos registros de check-ins.
- [x] Desenvolvimento inicial do pipeline ETL.
- [x] Modelagem inicial das bases analíticas.
- [ ] Auditoria integral do pipeline.
- [ ] Automação completa da atualização dos dados.
- [ ] Disponibilização de uma base demonstrativa.

### Fase 02 — Inteligência de Frequência

- [x] Dashboard de visão geral.
- [x] Análise da evolução mensal.
- [x] Análise por dia da semana.
- [x] Desenvolvimento do Friday Gap.
- [x] Diagnóstico das sextas-feiras.
- [x] Análise comparativa do Lotus Challenge.
- [x] Revisão metodológica do Friday Gap.
- [x] Revisão visual dos dashboards.
- [x] Publicação da V1.0 no Tableau Public.
- [ ] Auditoria integral dos indicadores.
- [ ] Automação do KPI de crescimento do Challenge.
- [ ] Organização das planilhas auxiliares.
- [ ] Análise aprofundada da frequência dos finais de semana.
- [ ] Comparação histórica entre sábados e domingos.
- [ ] Ampliação da avaliação da frequência por horário.

### Fase 03 — Inteligência de Programação

- [x] Consolidação inicial dos registros de treinamento.
- [x] Estruturação dos blocos de treinamento.
- [ ] Padronização completa dos movimentos.
- [ ] Desenvolvimento de uma taxonomia de treinamentos.
- [ ] Classificação dos estímulos e tipos de treino.
- [ ] Análise da distribuição dos estímulos.
- [ ] Análise de volume e frequência dos movimentos.
- [ ] Cruzamento entre programação e frequência.
- [ ] Avaliação dos Heavy Days.
- [ ] Avaliação dos benchmarks Girls e Heroes.
- [ ] Análise da periodização dos finais de semana.

### Fase 04 — Eficiência Operacional e Financeira

- [ ] Custo operacional por aula.
- [ ] Custo por presença.
- [ ] Taxa de ocupação por horário.
- [ ] Identificação de horários subutilizados.
- [ ] Avaliação da eficiência da grade.
- [ ] Análise de viabilidade econômica das turmas.
- [ ] Desenvolvimento de dashboards financeiros.
- [ ] Simulação de cenários operacionais.

### Fase 05 — Inteligência de Clientes

- [ ] Análise de retenção.
- [ ] Análise de churn.
- [ ] Segmentação por comportamento de frequência.
- [ ] Identificação de padrões de abandono.
- [ ] Monitoramento do engajamento.
- [ ] Desenvolvimento de indicadores de risco de evasão.

### Fase 06 — Intervenção e Monitoramento

- [ ] Planejamento de intervenções baseadas em dados.
- [ ] Implementação de estratégias operacionais.
- [ ] Acompanhamento dos indicadores.
- [x] Análise comparativa inicial antes e depois do Lotus Challenge.
- [ ] Avaliação aprofundada da efetividade das intervenções.
- [ ] Desenvolvimento de um ciclo de melhoria contínua.

### Fase 07 — Escalabilidade e Aplicação Comercial

- [ ] Padronização da metodologia.
- [ ] Desenvolvimento de uma arquitetura replicável.
- [ ] Validação em outros centros de treinamento.
- [ ] Desenvolvimento de dashboards personalizáveis.
- [ ] Automação da atualização dos indicadores.
- [ ] Estruturação de uma solução comercial de BI.
- [ ] Desenvolvimento de serviços de consultoria analítica.

---

## 💼 12. Visão de Negócio e Potencial Comercial

O Lotus CT Analytics representa a primeira aplicação de uma metodologia de inteligência de negócios especializada no mercado fitness.

A proposta é evoluir de um projeto aplicado a uma operação real para uma solução replicável em diferentes centros de treinamento.

### Público potencial

- Boxes de CrossFit.
- Academias.
- Centros de treinamento funcional.
- Estúdios de treinamento personalizado.
- Centros de preparação física.
- Gestores de operações esportivas.

### Proposta de valor

Transformar dados operacionais em informações estratégicas para apoiar:

- Otimização da grade de horários.
- Redução de desperdícios operacionais.
- Melhoria da utilização dos recursos.
- Planejamento da programação dos treinamentos.
- Aumento do engajamento.
- Desenvolvimento de estratégias de retenção.
- Monitoramento de intervenções.
- Tomada de decisão baseada em evidências.

### Metodologia de aplicação

```mermaid
flowchart LR
    A[Diagnóstico] --> B[Análise de Dados]
    B --> C[Identificação de Oportunidades]
    C --> D[Planejamento]
    D --> E[Intervenção]
    E --> F[Monitoramento]
    F --> G[Avaliação de Resultados]
    G --> A
```

O diferencial da proposta está na integração entre conhecimento técnico de treinamento, experiência em gestão esportiva e inteligência de dados.

A aplicação comercial ainda está em fase de desenvolvimento e validação.

---

## 🔒 13. Privacidade e Segurança

Este projeto utiliza dados provenientes de uma operação real.

A publicação dos dashboards foi realizada mediante autorização da Lotus CT para divulgação das informações operacionais.

Para preservar a privacidade dos alunos e as informações estratégicas da empresa, foram estabelecidas as seguintes diretrizes:

- Dados pessoais não devem ser disponibilizados publicamente.
- Bases brutas com registros individuais permanecem privadas.
- Credenciais e informações de autenticação não devem ser publicadas.
- Os dashboards apresentam indicadores de frequência e performance operacional.
- Os dados analíticos utilizados nas visualizações possuem granularidade por aula.
- As bases operacionais originais não são distribuídas diretamente pelo GitHub.
- A disponibilização de bases demonstrativas deverá respeitar os princípios da LGPD.

A publicação no Tableau Public pode permitir acesso aos dados subjacentes às visualizações.

Os CSVs e a estrutura do workbook passaram por revisão preliminar. A auditoria integral do conteúdo binário do extrato Hyper permanece como etapa de aprimoramento da governança.

---

## 📈 14. Competências Demonstradas

### Data Engineering

- Desenvolvimento de pipelines ETL.
- Extração de dados de múltiplas fontes.
- Tratamento de dados estruturados e não estruturados.
- Consolidação de bases históricas.
- Padronização de informações.
- Modelagem de dados.
- Validação de integridade.

### Data Analytics

- Análise exploratória de dados.
- Desenvolvimento de KPIs.
- Análise temporal.
- Análise comparativa.
- Investigação de padrões de comportamento.
- Identificação de oportunidades operacionais.
- Avaliação de intervenções.
- Revisão de regras de negócio.

### Business Intelligence

- Desenvolvimento de dashboards gerenciais.
- Visualização de dados.
- Construção de campos calculados.
- Data storytelling.
- Comunicação de insights.
- Suporte à tomada de decisão.
- Publicação de dashboards interativos.

### Business & Sports Management

- Gestão operacional.
- Planejamento estratégico.
- Gestão da programação de treinamentos.
- Identificação de problemas de negócio.
- Planejamento de intervenções.
- Monitoramento de performance.
- Desenvolvimento de soluções orientadas por dados.

---

## 👨‍💻 15. Sobre o Autor

### Victor Biscaia

**Data Analytics | Business Intelligence | Sports Management**

Profissional de Educação Física com aproximadamente 15 anos de experiência, incluindo gestão técnica, planejamento de treinamentos, coordenação de equipes e acompanhamento de performance.

Em transição para a área de Data Analytics e Business Intelligence, com foco na aplicação de tecnologia e inteligência de dados para solucionar problemas reais de negócio.

O Lotus CT Analytics representa a integração entre minha experiência profissional no esporte e minhas competências em engenharia de dados, análise de indicadores e Business Intelligence.

A proposta é utilizar o conhecimento de negócio adquirido ao longo da carreira como diferencial para o desenvolvimento de soluções analíticas.

### Contato e Portfólio

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Victor%20Biscaia-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/victor-biscaia/)

[![GitHub](https://img.shields.io/badge/GitHub-vbiscaia--ai-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/vbiscaia-ai)

[![Tableau](https://img.shields.io/badge/Tableau%20Public-Victor%20Biscaia-E97627?style=for-the-badge&logo=tableau&logoColor=white)](https://public.tableau.com/app/profile/victor.biscaia)

### Outros projetos de Data Analytics

| Projeto | Área de aplicação |
|---|---|
| [Análise de Confiabilidade Industrial](https://github.com/vbiscaia-ai/Analise_de_Confiabilidade_Industrial) | Inteligência operacional e manutenção industrial |
| [Alarmes Operacionais](https://github.com/vbiscaia-ai/Alarmes_Operacionais) | Monitoramento e análise de eventos operacionais |
| [Padrões de Fraudes em Estornos](https://github.com/vbiscaia-ai/Padroes_de_Fraudes_em_Estornos) | Análise de riscos e prevenção a fraudes |
| [FraudGuard AI](https://github.com/vbiscaia-ai/fraudguard-ai-engine) | Inteligência artificial aplicada à análise de fraudes |
| [Analytics Master Plan — Varejo](https://github.com/vbiscaia-ai/Analytics_Master_Plan_Varejo) | Business Intelligence, CRM e inteligência comercial |

---

## 📌 16. Status do Projeto

**Versão atual:** V1.0

**Etapa:** Inteligência de Frequência e Performance Operacional.

**Status:** Primeira entrega analítica publicada — desenvolvimento contínuo.

**Data de publicação:** Dezembro de 2026.

**Dashboard interativo:** [Lotus CT Analytics — Tableau Public](https://public.tableau.com/app/profile/victor.biscaia/viz/DashBoardLotusCT/01VisoGeral)

**Próxima entrega — V1.1:**

- Análise aprofundada dos finais de semana.
- Inteligência de programação.
- Automação dos indicadores.
- Evolução da governança dos dados.
- Eficiência operacional.

---

> Transformar dados em informação, informação em estratégia
> e estratégia em melhores decisões.

### FROM DATA TO BUSINESS DECISIONS.

---

**Desenvolvido por Victor Biscaia**

Lotus CT Analytics | 2026
