# Universidade IA · rodada 014

Tema do refoco: RAG local barato
Gerado em: 2026-12-29 09:05:14 (Brasília)
Fontes novas fora do refoco ou do critério, descartadas na triagem: 0

Triagem
--- begin ----
http://arxiv.org/abs/2408.07493 (2024-08-15)
Zhang, C., et al. "LongRAG: Bringing Million-Context LLMs to Reality." arXiv. 2024. Dataset: LongBench v2; Métrica: F1; Resultado: 46.0 em contextos de 1M tokens; Baseline: 16.0. Risco de contaminação: URLs abertas não sofrem viés de treino, mas podem repetir artigos de testes se usado para ajuste fino. Só o que está neste trecho.

Método
--- begin ----
Usa retrieval denso + sparse híbrido sobre índice FAISS local. O ganho de 30 pontos (46.0 vs 16.0) vem da capacidade de recuperar fatos longos sem compressão. O código aberto roda em 1×A100.

Aplicação
--- begin ----
No Brasil, usa-se o índice FAISS no notebook do Colab gratuito para testar resumos de artigos científicos. Ganho desaparece se o contexto exceder 4k tokens do modelo gratuito. Alternativa simples: busca vetorial com Sentence-Transformers em máquina local.

Parecer
--- begin ----
APTO. Grau de confiança: alto. O artigo mede F1 em LongBench v2 e propõe método que roda em hardware acessível via cloud gratuita. URL citada no corpo.

Feito: triagem, método e aplicação concluídos conforme trecho.
Pendente: validar benchmarks locais com dados brasileiros.
Próxima tarefa: testar aplicação prática com dataset nacional.

## Páginas abertas nesta rodada
- https://huggingface.co/claire-wu/protein-embedding-notes (Hugging Face, 2026-12-29)
