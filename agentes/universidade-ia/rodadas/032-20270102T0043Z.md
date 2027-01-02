# Universidade IA · rodada 032

Tema do refoco: RAG local barato
Gerado em: 2027-01-01 21:43:01 (Brasília)

## Triagem
- Artigo: xSleep-RAG: Retrieval-Augmented Generation for Explainable Sleep Foundation Models (preprint arXiv, 2026-12-30)
- Proposta: O xSleep-RAG conecta scores de doença de um modelo de sono com literatura clínica via recuperação e reranking, gerando explicações com citações.
- Fonte: https://arxiv.org/abs/2612.47513 — trecho conferido pelo código: "xSleep-RAG achieved 79.40% citation recall, 60.92% citation precision, and 68.94% citation F1."

## Método
- Conjunto de teste: Sleep Heart Health Study dataset
- Métrica: Acurácia de extração de doença, acurácia de vinculação de entidades médicas e recall/precisão/F1 de citação
- Resultado: Extração de doença alcançou 98,92% de acurácia; vinculação de entidades médicas alcançou 100% entre consultas corretamente extraídas; com os cinco artigos mais bem ranqueados, recall de citação foi 79,40%, precisão 60,92% e F1 68,94%.
- Referência: Não informado no resumo.
- Risco de contaminação: O resumo não discute contaminação; há risco provável de vazamento indireto, pois o modelo pré-treinado e os artigos recuperados do PubMed podem conter informações sobre o Sleep Heart Health Study.

## Aplicação
- Tarefa no Brasil: Implementar um protótipo que recebe o score de doença de um modelo de sono e gera explicação com citações via recuperação de abstracts do PubMed.
- Recurso: Acesso a PSG, idade e sexo, endpoint de embeddings/reranking e API do PubMed.
- Quando o ganho some: O ganho desaparece quando a extração da doença falha ou os abstracts recuperados não sustentam o score, incluindo risco de contaminação por artigos irrelevantes.
- Alternativa simples: Manter busca manual no PubMed e explicação curta baseada apenas no score e em três abstracts selecionados.

## Parecer
APTO (confiança média)

- Próximo passo verificável: Testar em 50 consultas rotuladas e verificar extração de doença ≥98,92% e F1 de citação ≥68,94%.

Feito: rodada 032 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: Testar em 50 consultas rotuladas e verificar extração de doença ≥98,92% e F1 de citação ≥68,94%.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.49463 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.48742 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47513 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47207 (arXiv, 2026-12-29)
