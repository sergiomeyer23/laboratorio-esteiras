# Universidade IA · rodada 025

Tema do refoco: agentes e multiagentes
Gerado em: 2026-12-31 00:43:55 (Brasília)

## Triagem
- Artigo: HYPER-MACNET: Task-Aware Hypergraphs for Collective Intelligence in Multi-Agent LLMs (preprint arXiv, 2026-12-29)
- Proposta: O artigo propõe o HYPER-MACNET, um framework de hipergrafo consciente da tarefa que coordena agentes LLM em subtarefas acopladas por dependências e restrições compartilhadas, com roteador determinístico por hiperaresta e verificações de consistência entre predecessores.
- Fonte: https://arxiv.org/abs/2612.46302 — trecho conferido pelo código: "joint collaboration achieves a constraint satisfaction rate of 73.3% versus 40.7%"

## Método
- Conjunto de teste: 50 complex planning tasks, o benchmark CLM de 110 tarefas e três benchmarks padrão.
- Métrica: Taxa de satisfação de restrições, mean rank, macro-average score e concordância NDCG@3.
- Resultado: 73.3% vs 40.7% (32.56 pontos percentuais) em satisfação de restrições; mean rank 1.34 vs 3.15 no CLM; macro-average 70.35 vs 66.32; concordância LLM-humano de 81.9% em NDCG@3.
- Referência: Um matched pairwise replacement para satisfação de restrições e o baseline mais forte avaliado para rank e macro-average.
- Risco de contaminação: Não informado no resumo; o risco provável não pode ser avaliado sem detalhes de divisão e deduplicação dos dados.

## Aplicação
- Tarefa no Brasil: Planejamento de rotas de entrega com restrições de janela de tempo em frota pequena
- Recurso: LLM open-source local e servidor com 16 GB RAM
- Quando o ganho some: Ganho desaparece quando tarefas são independentes ou com poucas restrições
- Alternativa simples: Heurística greedy de ordenação por proximidade

## Parecer
APTO (confiança média)

- Próximo passo verificável: Implementar protótipo com 10 rotas reais e medir satisfação de restrições

Feito: rodada 025 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: Implementar protótipo com 10 rotas reais e medir satisfação de restrições

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.48259 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47592 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.46302 (arXiv, 2026-12-29)
- https://arxiv.org/abs/2612.38990 (arXiv, 2026-12-23)
