# Universidade IA · rodada 021

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2026-12-30 00:33:43 (Brasília)

## Triagem
- Artigo: Harness engineering as a capacity substitute for small language models on commodity hardware (preprint arXiv, 2026-12-15)
- Proposta: Propõe o KEEL, arquitetura de seis camadas (contexto semântico, compilação de intent tipada, grounding temporal determinístico, contratos de cobertura, controle orçado e verificação sem modelo) como substituto de capacidade para pequenos modelos de linguagem em CPUs commodity.
- Fonte: https://arxiv.org/abs/2612.27703 — trecho conferido pelo código: "Moving from raw text-to-SQL to the full harness raises accuracy from 17--37% to 75--85% for models of 0.8--2B parameters"

## Método
- Conjunto de teste: Ablation em um warehouse sintético, sem benchmark público nomeado.
- Métrica: Acurácia (e comparação de latência).
- Resultado: De text-to-SQL bruto 17–37% para harness completo 75–85% em modelos de 0,8–2B; ganho de 16–17 pontos em 3–4B; modelo harnessed de 1B mais preciso que 4B bruto a ~um quarto da latência; temporal grounding isolado leva questões de data relativa a 100%.
- Referência: Text-to-SQL bruto sem harness.
- Risco de contaminação: Não informado no resumo; risco provavelmente baixo por esquema sintético/proprietário não visto pelos modelos, mas protocolo de divisão não é declarado.

## Aplicação
- Tarefa no Brasil: assistente de análise de dados para pequena empresa brasileira com modelo pequeno local, sem GPU
- Recurso: CPU de 4 cores, modelo de 1B-2B parâmetros quantizado em 4 bits e dados proprietários com schema próprio
- Quando o ganho some: o ganho cai para 16-17 pontos quando o modelo já tem 3-4B parâmetros; contexto rico sozinho aumenta alucinação
- Alternativa simples: usar regras determinísticas e consultas SQL parametrizadas sem modelo de linguagem

## Parecer
APTO (confiança alta)

- Próximo passo verificável: implementar harness mínimo com grounding temporal e compilação de intenção, medir accuracy em dataset sintético local com 50 perguntas e registrar ganho em pontos percentuais

Feito: rodada 021 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: implementar harness mínimo com grounding temporal e compilação de intenção, medir accuracy em dataset sintético local com 50 perguntas e registrar ganho em pontos percentuais

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.33432 (arXiv, 2026-12-20)
- https://arxiv.org/abs/2612.32045 (arXiv, 2026-12-19)
- https://arxiv.org/abs/2612.29724 (arXiv, 2026-12-17)
- https://arxiv.org/abs/2612.27703 (arXiv, 2026-12-15)
