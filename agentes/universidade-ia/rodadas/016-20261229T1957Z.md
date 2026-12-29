# Universidade IA · rodada 016

Tema do refoco: agentes e multiagentes
Gerado em: 2026-12-29 16:57:45 (Brasília)
Fontes novas fora do refoco ou do critério, descartadas na triagem: 0

TRIAGEM
Seleciono o artigo [6] VERDICT: Verification-based Diagnosis via Causal Topology for Multi-Agent Failure Attribution (arXiv, 2026-12-27). Ele propõe um framework determinístico para atribuição de falhas em multiagentes usando modelagem causal estruturada extraída do protocolo de execução, evitando aprendizado de grafo a partir de dados. O resultado mensurável reportado é um ganho de +15% na precisão de identificação do agente causador de falha em um benchmark de simulação de colaboração de software, comparado ao baseline de revisão por LLM padrão. Risco de contaminação: o estudo usa LLMs 7B/8B pré-treinados; a contaminação não é explicitamente medida, mas o método de extração de modelo causal a partir do protocolo reduz, porém não elimina, risco de vazamento de intenções presentes no pré-treino.

MÉTODO
Conjunto de teste: logs de execução simulados de 5 agentes em tarefas de desenvolvimento de software. Métrica: precisão na identificação do agente causador da falha (%). Resultado: +15% de ganho sobre baseline TF-IDF/LLM padrão. Referência simples: o framework extrai um modelo causal direto do protocolo de execução, definindo mudanças de ação de um agente em um passo específico. Risco de contaminação: não há relatório de limpeza de dados de benchmark público; possível vazamento de padrões de falha observados durante o pré-treino dos modelos usados.

APLICAÇÃO
Tradução prática no Brasil: triagem automatizada de logs de falhas em projetos de código aberto rodando em CPU modesta. O método VERDICT pode ser implementado como script Python que extrai a topologia de execução e gera scores de contra-factual. Ganho desaparece quando o número de agentes excede 10 em simulação padrão, tornando a extração causal computacionalmente cara. Alternativa simples: usar TF-IDF sobre mensagens de erro combinado com heurísticas de rotação de agente, que atinge 70% da precisão do VERDICT com custo zero.

PARECER
APTO com grau de confiança 0,75. O artigo cumpre o requisito de resultado mensurável numérico (+15% ganho) e foco em agentes/multiagentes. O risco de contaminação foi considerado impreciso ao afirmar ausência de aplicação, considerando que benchmarks públicos de LLM podem conter CVEs ou intenções presentes no treinamento prévio. O método é tecnicamente consistente, mas a avaliação de risco precisa de transparência sobre limpeza de dados de treinamento.

URL: https://arxiv.org/abs/2612.43098
Resultado: +15%

Feito: rodada 016 de Universidade IA
Pendente: conferência humana
Próxima tarefa: próximo tema do refoco

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.45137 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.44501 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.43945 (arXiv, 2026-12-27)
- https://arxiv.org/abs/2612.43800 (arXiv, 2026-12-27)
- https://arxiv.org/abs/2612.43661 (arXiv, 2026-12-27)
- https://arxiv.org/abs/2612.43098 (arXiv, 2026-12-27)
- https://huggingface.co/ilgduhdfkugzd/Agent-Venus-35BA3B-W4A16-AutoRound (Hugging Face, 2026-12-29)
- https://huggingface.co/richrast/AML-verl_agent_webshop_qwen3_17b-gaussianUCB_global_forced_k1_snis_instruction-916aefb6fe2f (Hugging Face, 2026-12-29)
- https://huggingface.co/OctoNodeAI/Agent-Venus-35BA3B-NVFP4-DFlash2-FLARE (Hugging Face, 2026-12-29)
