# Churn/Retenção — Predição de Cancelamento de Clientes

*Parte da série **Databricks de Ponta a Ponta***

![CI](https://github.com/<seu-usuario>/churn-retencao-databricks/actions/workflows/ci.yml/badge.svg) ![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Problema de negócio
Perder um cliente custa mais caro do que retê-lo, mas o orçamento de retenção é limitado — não dá para agir sobre todos os clientes, só sobre os de maior risco real. O objetivo é identificar, com antecedência de 90 dias, quais clientes têm maior probabilidade de cancelar, para que a ação de retenção chegue a tempo e seja direcionada a quem realmente precisa dela.

## Base de dados
- **Telco Customer Churn — IBM** (Kaggle) — https://www.kaggle.com/datasets/blastchar/telco-customer-churn — 7.043 clientes, 21 variáveis (tipo de contrato, tempo de permanência, serviços contratados, método de pagamento, cobrança mensal) e variável-alvo `Churn` (Yes/No)

## Métrica-alvo
- **Métrica primária:** recall ≥ 75% na classe "churn" — prioriza não deixar cliente de risco passar despercebido
- **Métrica de controle:** precisão ≥ 55% na mesma classe — para a ação de retenção não virar custo desperdiçado em falsos positivos em excesso
- **Métrica de negócio:** ROI estimado da campanha de retenção (custo da ação vs. valor do cliente retido)

## Hipóteses
1. **H1 — Contrato mês a mês como maior fator de risco:** clientes com contrato mês a mês têm probabilidade de churn significativamente maior do que clientes com contrato de 1 ou 2 anos, porque o custo de saída é menor.
2. **H2 — Ausência de serviços adicionais aumenta o risco:** clientes sem serviços de suporte técnico ou segurança online têm maior propensão a cancelar do que clientes com esses add-ons, por terem menor vínculo percebido com o provedor.

## Perguntas de investigação
1. **Quais variáveis** (tipo de contrato, tempo de permanência, método de pagamento, serviços contratados) mais explicam o churn, segundo importância de features?
2. **O AutoML do Databricks consegue chegar perto (ou superar) o modelo customizado XGBoost**, justificando seu uso como benchmark rápido antes de investir tempo num modelo sob medida?
3. **Existe um segmento de clientes de alto valor com risco desproporcional** (por exemplo, tempo de permanência baixo mas ticket mensal alto) que merece prioridade na ação de retenção?
4. **Qual o ROI estimado de uma campanha de retenção** direcionada pelo modelo, comparando o custo da ação com o valor esperado dos clientes retidos?

## Modelo
- **Benchmark rápido:** AutoML do Databricks, para ter uma referência de performance sem investir tempo de engenharia de features
- **Modelo customizado:** XGBoost, com feature engineering dedicado (ex.: razão entre cobrança mensal e tempo de permanência, combinação de serviços contratados)
- **Decisão documentada:** comparação explícita entre os dois — se o ganho do modelo customizado sobre o AutoML não justificar o tempo investido, essa é uma decisão sênior legítima a ser registrada, não só "qual teve o número mais alto"

## Arquitetura no Databricks (pipeline ponta a ponta)
1. **Bronze** — ingestão do dataset
2. **Silver** — feature engineering (tenure, tipo de contrato, serviços combinados)
3. **Gold** — feature table pronta para treino
4. **Treino** — AutoML como benchmark, depois XGBoost customizado, ambos versionados no MLflow
5. **Produção** — Model Serving
6. **Monitoramento** — Lakehouse Monitoring de drift

## Limitações assumidas
- O dataset é de uma empresa de telecomunicações, não do setor de seguros — usado aqui como treino de metodologia de churn, transferível para o domínio real (seguros), mas os coeficientes e padrões específicos não são diretamente aplicáveis sem readequação ao domínio

## Status
Módulo novo, fecha lacuna de domínio identificada — ainda não iniciado.
