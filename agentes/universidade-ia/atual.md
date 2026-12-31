# Universidade IA · rodada 026

Tema do refoco: RAG local barato
Gerado em: 2026-12-31 15:41:43 (Brasília)

## Triagem
- Artigo: ReTempo: Deadline-Aware RAG Serving with Shared Retrieval over Evolving Knowledge Bases (preprint arXiv, 2026-12-30)
- Proposta: O artigo propõe o ReTempo, um sistema de serving de RAG sensível a prazos que compartilha recuperação sobre bases de conhecimento em evolução e divide scans entre CPU e DPU. Ele usa previsão de impacto de publicação, otimização de horizonte rolante e poda para melhorar completude e pontualidade das respostas.
- Fonte: https://arxiv.org/abs/2612.47942 — trecho conferido pelo código: "ReTempo achieves end-to-end speedups of up to 16.66x over LangChain and 17.62x over RoutIR."

## Método
- Conjunto de teste: não informado no resumo (índice de 10 milhões de vetores, replay de trace e hardware físico)
- Métrica: speedup end-to-end e taxa de respostas no prazo (on-time answer rate)
- Resultado: speedups de até 16.66x sobre LangChain e 17.62x sobre RoutIR; com compartilhamento equivalente, speedup médio de 1.76x e taxa de respostas no prazo de 39.9% para 56.1%
- Referência: LangChain e RoutIR
- Risco de contaminação: O resumo não aborda contaminação; risco provável de viés por replay de trace e hardware físico, além de benchmark não nomeado.

## Aplicação
- Tarefa no Brasil: Atendimento de perguntas sobre legislação municipal usando base de 10 mil documentos em CPU única
- Recurso: CPU e índice vetorial local sem DPU
- Quando o ganho some: Sem DPU e abaixo de 10 milhões de vetores, o speedup de 16,66x não se repete
- Alternativa simples: LangChain com cache de retrieval compartilhado entre requisições

## Parecer
DESCARTADO (confiança alta)

- Próximo passo verificável: Medir on-time answer rate com LangChain baseline em 100 consultas e comparar com 56,1% relatado

Feito: rodada 026 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: Medir on-time answer rate com LangChain baseline em 100 consultas e comparar com 56,1% relatado

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.48742 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47942 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47513 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47207 (arXiv, 2026-12-29)
