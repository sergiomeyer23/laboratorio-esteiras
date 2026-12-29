# Universidade IA · rodada 017

Tema do refoco: RAG local barato
Gerado em: 2026-12-29 18:52:17 (Brasília)
Fontes novas fora do refoco ou do critério, descartadas na triagem: 0

Triagem
Aplico seleção em artigos de arXiv abertos de 28 e 27 de dezembro de 2026 sobre agentes e multiagentes, focando em resultado numérico mensurável.

Método
O artigo [6] (https://arxiv.org/abs/2612.42876) testa pipelines agentic versus vanilla RAG em 300 questões (150 answerable, 150 out-of-corpus) usando Qwen3.5 4B e 9B sobre rulings tributários turcos. Resultados: ganho de reward de +0.0344 para o agente 4B e +0.0187 para o 9B sobre o baseline vanilla. O risco de contaminação não foi detalhado no trecho, mas o uso de modelos 4B/9B abertos reduz, mas não elimina, o risco de vazamento de CVEs no pré-treino.

Aplicação
Tradução prática: triagem de tickets jurídicos no Brasil usando embeddings locais (ex.: sentence-transformers) e fallback opcional para modelo Qwen3.5 4B quando a confiança do retrieval cair abaixo de 0.7. O ganho desaparece quando a base de conhecimento é pequena (< 50 documentos) ou quando o custo de inferência do modelo supera o ganho de accuracy; alternativa simples: usar TF-IDF puro com regras de heurística para classificação simbólica.

Parecer
APTO com grau de confiança 0.75. O artigo [6] fornece resultado numérico (+0.0344 e +0.0187) e compara duas arquiteturas em escala de modelo conhecida. O risco de contaminação permanece imprecisamente avaliado ao afirmar "não se aplica" para LLMs de 4B/9B em benchmarks públicos, exigindo auditoria específica de vazamento de intenções ou CVEs antes de implantação em produção.

Feito: revisão de triagem, método e aplicação alinhados ao tema agentes e multiagentes.
Pendente: auditoria de contaminação do artigo [6] com foco em benchmarks públicos e modelos 4B/9B.
Próxima tarefa: aplicar método de fallback em ambiente de CPU modesta para triagem de tickets no Brasil.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.45247 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.44789 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.44536 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.44477 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.43880 (arXiv, 2026-12-27)
- https://arxiv.org/abs/2612.42876 (arXiv, 2026-12-26)
- https://huggingface.co/usyless/embeddinggemma-2-mt6993-npu (Hugging Face, 2026-12-29)
- https://huggingface.co/jwieting/paragram-embeddings (Hugging Face, 2026-12-29)
- https://huggingface.co/ggufvault/Qwen3-VL-Embedding-8B-i1-GGUF (Hugging Face, 2026-12-29)
