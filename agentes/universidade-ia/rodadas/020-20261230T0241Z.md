# Universidade IA · rodada 020

Tema do refoco: RAG local barato
Gerado em: 2026-12-29 23:41:14 (Brasília)

## Triagem
- Artigo: MAG: Unifying Retrieval, Reranking, and Search Planning through Shared Parameters (preprint arXiv, 2026-12-22)
- Proposta: MAG unifica recuperação, reranking e planejamento de busca compartilhando pesos em um modelo de 4B parâmetros, usando camadas iniciais para recuperar, intermediárias para filtrar e todas para reclassificar; alcança 94.85% de recall@10 no MuSiQue e ablações mostram 54.0% vs 50.0% com query adicional e queda para 43.5% ao mascarar a entidade conectora.
- Fonte: https://arxiv.org/abs/2612.37124 — trecho conferido pelo código: "MAG achieves 94.85% final recall@10 on MuSiQue."

## Método
- Conjunto de teste: MuSiQue, em cenário de busca multi-hop com candidatos de hops posteriores.
- Métrica: recall@10, incluindo recall final@10 e recall@10 em evidências não citadas anteriormente.
- Resultado: MAG alcança 94,85% de recall final@10 no MuSiQue; em evidências não citadas, um reranker de 12 camadas com pergunta e consulta obtém 54,0% contra 50,0% de um reranker de 32 camadas só com pergunta, caindo para 43,5% ao mascarar a entidade; um filtro raso rescoring 20 de 100 passagens reduz o tempo de reranking em 26% com recall final similar, e adapters separados melhoram o recall de teste em 0,7 ponto percentual ao custo de memória de pico de 13,7 para 20,9 GB.
- Referência: Comparação principal com reranker de 32 camadas usando apenas a pergunta original e, no caso de adapters, com compartilhamento de parâmetros sem adapters separados.
- Risco de contaminação: O resumo não informa procedimentos anti-vazamento ou splits; o risco provável é de contaminação se o treino incluir passagens, entidades ou questões relacionadas ao MuSiQue, mas isso não é detalhado.

## Aplicação
- Tarefa no Brasil: RAG multi-hop local para responder perguntas sobre documentos públicos brasileiros, reutilizando um modelo 4B para recuperação, filtragem e replanejamento.
- Recurso: Um GPU com pico de 13,7 GB e armazenamento para o modelo 4B e 100 passagens por consulta.
- Quando o ganho some: O ganho desaparece quando a consulta não nomeia a entidade conectiva ou quando o conjunto candidato não vem de hops posteriores; mascarar a entidade reduz 54,0% para 43,5%.
- Alternativa simples: Usar reranker de 32 camadas apenas com a pergunta, ou filtro raso com rescoring de 20 de 100 passagens para economizar 26% do tempo.

## Parecer
APTO (confiança média)

- Próximo passo verificável: Criar 50 perguntas multi-hop sobre corpus local e medir recall@10 com e sem a entidade na consulta; concluir se a versão de 12 camadas supera o baseline de 32 camadas em pelo menos 4,0 pontos.

Feito: rodada 020 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: Criar 50 perguntas multi-hop sobre corpus local e medir recall@10 com e sem a entidade na consulta; concluir se a versão de 12 camadas supera o baseline de 32 camadas em pelo menos 4,0 pontos.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.42468 (arXiv, 2026-12-26)
- https://arxiv.org/abs/2612.38955 (arXiv, 2026-12-23)
- https://arxiv.org/abs/2612.37492 (arXiv, 2026-12-22)
- https://arxiv.org/abs/2612.37124 (arXiv, 2026-12-22)
