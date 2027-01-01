# Universidade IA · rodada 031

Tema do refoco: agentes e multiagentes
Gerado em: 2027-01-01 18:43:55 (Brasília)

## Triagem
- Artigo: FIRMAS: An Evidence-Grounded Multi-Agent Review System for Quantamental Equity Allocation (preprint arXiv, 2026-12-31)
- Proposta: FIRMAS é um sistema multiagente de revisão de investimentos quantamental com 14 agentes LLM, onde cada afirmação é vinculada a evidências recuperadas e guardrails verificam notas e relatórios. Um backtest de 52 semanas em 15 ações europeias de grande capitalização mostra melhora na seleção por momentum e superação do benchmark MOM após custos de transação.
- Fonte: https://arxiv.org/abs/2612.50755 — trecho conferido pelo código: "Cumulative returns are 58.03% net and 74.19% gross, versus 34.18% and 37.25% for MOM."

## Método
- Conjunto de teste: Backtest de 52 semanas em 2025 com 15 ações europeias de grande capitalização.
- Métrica: Retornos cumulativos líquidos e brutos, além de retornos ajustados ao risco.
- Resultado: Retornos cumulativos de 58,03% líquido e 74,19% bruto, contra 34,18% e 37,25% para o MOM.
- Referência: Momentum (MOM), superando também todos os outros benchmarks em retornos ajustados ao risco.
- Risco de contaminação: O resumo não discute contaminação; o risco provável é vazamento de conhecimento prévio dos LLMs sobre preços e resultados de 2025, além de possível sobreajuste ao período de teste.

## Aplicação
- Tarefa no Brasil: Reproduzir a pipeline de 14 agentes LLM para revisar 15 ações brasileiras large-cap, com guardrails de evidência e regra determinística de pesos, em backtest de 52 semanas.
- Recurso: API de LLM de baixo custo, dados de preços e fundamentals de ações brasileiras e orçamento próximo a EUR 22 para inferência.
- Quando o ganho some: O ganho desaparece se o unsupported share subir acima de 10.6% na síntese ou se custos superarem EUR 0.03 por brief.
- Alternativa simples: Usar um único agente LLM com prompt de evidência e regra determinística de pesos, sem comitê.

## Parecer
APTO (confiança média)

- Próximo passo verificável: Rodar backtest de 52 semanas em 15 ações brasileiras medindo cumulative return net vs MOM e unsupported share por camada; concluir se net supera MOM após custos.

Feito: rodada 031 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: Rodar backtest de 52 semanas em 15 ações brasileiras medindo cumulative return net vs MOM e unsupported share por camada; concluir se net supera MOM após custos.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.50755 (arXiv, 2026-12-31)
- https://arxiv.org/abs/2612.50113 (arXiv, 2026-12-31)
- https://arxiv.org/abs/2612.48259 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47592 (arXiv, 2026-12-30)
