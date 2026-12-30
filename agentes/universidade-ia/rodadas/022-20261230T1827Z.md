# Universidade IA · rodada 022

Tema do refoco: agentes e multiagentes
Gerado em: 2026-12-30 15:27:47 (Brasília)

## Triagem
- Artigo: From Prompt to Impact: A Multi-Agent System for Causal Analysis with Credibility-Gated Estimation (preprint arXiv, 2026-12-28)
- Proposta: CAUSA é um sistema multiagente que transforma uma pergunta em linguagem natural em relatório causal com pontuação de credibilidade e se recusa a estimar quando os dados não suportam identificação.
- Fonte: https://arxiv.org/abs/2612.45560 — trecho conferido pelo código: "the gate decides correctly 94.3% of the time with a 1.0% false-proceed rate"

## Método
- Conjunto de teste: não informado no resumo (628 labeled datasets, mas sem nome de benchmark)
- Métrica: acurácia da decisão do gate (proceed/refuse)
- Resultado: gate decide corretamente 94.3% das vezes com 1.0% de false-proceed rate; acurácia geral de 52.5% para 90.5%; CAUSA 97.2% vs oci-agent 76.6%; recupera as nove estimativas canônicas publicadas dentro dos intervalos de confiança
- Referência: oci-agent
- Risco de contaminação: não informado no resumo; risco provável moderado se os 628 datasets rotulados forem públicos e usados para calibração, mas o resumo não descreve split ou isolamento

## Aplicação
- Tarefa no Brasil: Usar CAUSA para responder se uma intervenção local teve efeito causal, gerando relatório com score de credibilidade e recusando estimar quando a identificação não for suportada.
- Recurso: Dados observacionais com variáveis de confusão/identificação, código determinístico para decisões estatísticas e um revisor independente; o artigo avalia a gate em 628 bases rotuladas.
- Quando o ganho some: O ganho desaparece quando os dados não suportam as hipóteses de identificação ou a gate indica recusa; perturbações de hiperparâmetros mudam no máximo 6% das decisões.
- Alternativa simples: Aplicar um checklist manual de suposições causais e estimar apenas desenhos simples, como diferença em diferenças, sem agente multiagente.

## Parecer
APTO (confiança média)

- Próximo passo verificável: Selecionar uma base observacional local, rodar a gate de credibilidade e registrar se ela procede ou recusa; conclusão quando houver decisão reproduzível em ao menos uma base.

Feito: rodada 022 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: Selecionar uma base observacional local, rodar a gate de credibilidade e registrar se ela procede ou recusa; conclusão quando houver decisão reproduzível em ao menos uma base.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.46302 (arXiv, 2026-12-29)
- https://arxiv.org/abs/2612.45560 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.38990 (arXiv, 2026-12-23)
- https://arxiv.org/abs/2612.37607 (arXiv, 2026-12-22)
