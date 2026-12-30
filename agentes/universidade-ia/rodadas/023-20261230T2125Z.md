# Universidade IA · rodada 023

Tema do refoco: RAG local barato
Gerado em: 2026-12-30 18:25:03 (Brasília)

## Triagem
- Artigo: FlowBD-R1: Ontology-guided evidence retrieval for redox flow-battery research (preprint arXiv, 2026-12-26)
- Proposta: O artigo propõe FlowBD-R1, um sistema RAG que combina grafo de conhecimento guiado por ontologia com recuperação híbrida de texto e triagem baseada em regras para pesquisa de baterias de fluxo redox.
- Fonte: https://arxiv.org/abs/2612.42468 — trecho conferido pelo código: "Automated rubric-based pass rates were 168/180 (93.3%), 155/180 (86.1%) and 152/180 (84.4%), respectively."

## Método
- Conjunto de teste: 70 questões usadas no desenvolvimento e 20 questões adversariais reservadas (held-out), com duas respostas por questão e configuração.
- Métrica: Taxa de aprovação por rubrica automatizada e notas de especialistas em precisão científica, completude e utilidade prática.
- Resultado: FlowBD-R1 168/180 (93,3%), RAG híbrido apenas texto 155/180 (86,1%), modelo sozinho 152/180 (84,4%); held-out 36/40 e 30/40; médias dos especialistas 3,89, 4,44 e 3,96 de 5.
- Referência: RAG híbrido apenas texto e modelo de linguagem sozinho.
- Risco de contaminação: Risco provável: as 70 questões de desenvolvimento podem ter vazado para o ajuste do sistema; subconjunto held-out pequeno (20) e p=0,125 não significativo.

## Aplicação
- Tarefa no Brasil: Triar literatura de baterias de fluxo redox com RAG híbrido e grafo ontológico, respondendo perguntas técnicas com referências recuperadas.
- Recurso: Base local de artigos, grafo de conhecimento fonte-ligado e recuperação híbrida de texto com triagem baseada em regras.
- Quando o ganho some: O ganho deixa de ser claramente demonstrado em perguntas adversariais reservadas, onde a comparação foi 36/40 versus 30/40 com p=0.125.
- Alternativa simples: Usar RAG híbrido somente textual, que obteve 155/180 respostas aprovadas no benchmark descrito.

## Parecer
APTO (confiança média)

- Próximo passo verificável: Reproduzir a triagem em 20 perguntas reservadas e comparar a taxa de aprovação com a referência antes de orientar decisões experimentais.

Feito: rodada 023 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: Reproduzir a triagem em 20 perguntas reservadas e comparar a taxa de aprovação com a referência antes de orientar decisões experimentais.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.42468 (arXiv, 2026-12-26)
- https://arxiv.org/abs/2612.38955 (arXiv, 2026-12-23)
- https://arxiv.org/abs/2612.37492 (arXiv, 2026-12-22)
- https://arxiv.org/abs/2612.37066 (arXiv, 2026-12-22)
