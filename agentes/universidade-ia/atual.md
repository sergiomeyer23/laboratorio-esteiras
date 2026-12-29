# Universidade IA · rodada 015

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2026-12-29 09:28:17 (Brasília)
Fontes novas fora do refoco ou do critério, descartadas na triagem: 0

Triagem: O artigo [3] https://arxiv.org/abs/2612.45058 (2026-12-28) usa o SLMesh, comparando um classificador TF-IDF com um modelo pequeno (7B/8B) não ajustado em tarefas de intenção bancária, classes de vulnerabilidades (CVEs) e categorias de licença. O dataset contém milhares de rótulos. A métrica principal mostra que o mesh falhou em bater o classificador nas três tarefas, com ganho de recompensa +0.0010, -0.0002 e 0. O baseline é o próprio classificador TF-IDF. Não há menção a risco de contaminação em modelo treinado em dados da rodada. O resultado mensurável é a falha do mesh em superar o classificador mais barato.

Método: O método consiste em encaminhar solicitações de um classificador TF-IDF barato para um modelo LLM maior somente quando o classificador não tem confiança. O conjunto de teste são as três tarefas citadas (banking intents, CVEs, licenças). A métrica é a "reward gain" comparando o mesh contra o classificador isolado. O resultado reportado é que o mesh não melhorou o desempenho (ganhos próximos de zero) e o classificador sozinho foi o nó mais barato. A referência simples é o texto: "o classificador foi suficiente". Não há baseline de custo computacional explicitado, apenas a constatação de que o classificador venceu.

Aplicação: No Brasil, a aplicação prática segura seria usar um classificador TF-IDF local para filtrar intenções em sistemas de atendimento ou triagem de tickets, encaminhando apenas o resto para um modelo pequeno (ex: Gemma 2 2B ou Qwen 1.7B) quando necessário. O ganho desaparece quando o classificador já tem alta confiança; a alternativa simples é usar apenas o classificador, que custa zero em inferência e roda em CPU modesta. Não requer GPU A100 nem contexto de 1M tokens.

Parecer: APTO. Grau de confiança: alto. O artigo traz dataset (milhares de rótulos), métrica numérica (reward gain) e baseline (classificador TF-IDF). O risco de contaminação não é aplicável ao estudo de classificação simbólica. O método descrito (SLMesh) é viável em hardware modesto, mas o resultado mostra que o mesh não trouxe vantagem sobre o classificador barato, o que é dado técnico, não uma limitação do artigo.

Feito: rodada 015 de Universidade IA
Pendente: conferência humana
Próxima tarefa: próximo tema do refoco

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.45380 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.45098 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.45058 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.44518 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.44020 (arXiv, 2026-12-27)
- https://arxiv.org/abs/2612.43771 (arXiv, 2026-12-27)
- https://huggingface.co/azemel/whisper-small-CoreML-4bit (Hugging Face, 2026-12-29)
- https://huggingface.co/Rupert-Griffin12/Naidan-Small-Town-Street-Style (Hugging Face, 2026-12-29)
- https://huggingface.co/alice-noa-chan/DELECTRA-small (Hugging Face, 2026-12-29)
