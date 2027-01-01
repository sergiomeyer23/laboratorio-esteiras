# Universidade IA · rodada 030

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2027-01-01 15:53:11 (Brasília)

## Triagem
- Artigo: Overthinking Contagion Collapse: Finite-Budget Thinking-Mode Distillation Failure and Zero-Teacher RL Recovery (preprint arXiv, 2026-12-31)
- Proposta: Diagnostica Overthinking Contagion Collapse na destilação on-policy de um teacher verbose de 4B em modelos pequenos (0.6B-8B) e propõe recuperação via zero-teacher length-aware RL com Budget-GRPO.
- Fonte: https://arxiv.org/abs/2612.49677 — trecho conferido pelo código: "Our minimal diagnostic reference Budget-GRPO lifts 3-seed MATH@2048 by +15.8 pp (0.6B) and +23.9 pp (1.7B)"

## Método
- Conjunto de teste: MATH@2048 (3 seeds)
- Métrica: accuracy em pontos percentuais
- Resultado: Budget-GRPO eleva MATH@2048 em +15.8 pp (0.6B) e +23.9 pp (1.7B); SelfSup-Budget-GRPO empata em 49.0% vs. 49.2%.
- Referência: baselines de RL publicados (Arora & Zanette Pareto-domina ambas as escalas)
- Risco de contaminação: Não informado no resumo; risco provável de sobreposição entre dados de treino e o benchmark MATH, não avaliado no texto.

## Aplicação
- Tarefa no Brasil: Fine-tuning de Qwen3-0.6B ou 1.7B com Budget-GRPO para resolver problemas do MATH-500 em português, usando provedores gratuitos como Colab ou Hugging Face Spaces
- Recurso: GPU gratuita (Colab T4) e budget de 1k-4k tokens por resposta
- Quando o ganho some: O ganho desaparece acima de 4k tokens ou em modelos 8B, onde o Overthinking Contagion Collapse persiste
- Alternativa simples: Usar SelfSup-Budget-GRPO, que iguala Budget-GRPO (49.0% vs 49.2%) sem teacher rollouts nem labels de verdade

## Parecer
APTO (confiança média)

- Próximo passo verificável: Reproduzir Budget-GRPO em Qwen3-0.6B no Colab e medir MATH@2048; sucesso se atingir +15.8 pp em 3 seeds

Feito: rodada 030 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: Reproduzir Budget-GRPO em Qwen3-0.6B no Colab e medir MATH@2048; sucesso se atingir +15.8 pp em 3 seeds

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.49677 (arXiv, 2026-12-31)
- https://arxiv.org/abs/2612.49664 (arXiv, 2026-12-31)
- https://arxiv.org/abs/2612.49216 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.48084 (arXiv, 2026-12-30)
