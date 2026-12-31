# Universidade IA · rodada 024

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2026-12-30 21:29:13 (Brasília)

## Triagem
- Artigo: LoRA Fine-Tuning of Small Language Models for CWE-Aware Software Vulnerability Detection: A Comparative Study of Four Instruction-Tuned Models (preprint arXiv, 2026-12-29)
- Proposta: O artigo propõe fine-tuning com LoRA de quatro SLMs de uso geral em um corpus C/C++ enriquecido com CWE derivado do DiverseVul, avaliando cada modelo antes e depois no mesmo conjunto held-out de 200 amostras. Os resultados medidos incluem ganho de 15,4 pontos percentuais de acurácia (de 6,8% para 63,6%), cosine de 0,523 para 0,785 e BERTScore F1 de 0,816 para 0,937, com CWE exact-match médio de 25,75% (melhor 40,0% para Gemma-2-2B-it), usando GPT-4o-mini como referência externa (F1 0,7229, CWE 8,5%).
- Fonte: https://arxiv.org/abs/2612.47034 — trecho conferido pelo código: "Averaged across the four models, fine-tuning raises classification accuracy by 15.4 percentage points"

## Método
- Conjunto de teste: conjunto de teste fixo de 200 amostras held-out de um corpus C/C++ enriquecido em CWE derivado do DiverseVul
- Métrica: acurácia de classificação, similaridade cosseno Sentence-BERT, BERTScore F1 e acurácia de CWE exact match
- Resultado: Média entre os quatro modelos: acurácia de classificação sobe 15,4 pontos percentuais (de 6,8% para 63,6% nas 200 amostras), similaridade cosseno de 0,523 para 0,785, BERTScore F1 de 0,816 para 0,937 e CWE exact match de 0,0% para 25,75% (melhor 40,0% no Gemma-2-2B-it)
- Referência: GPT-4o-mini sem fine-tuning (F1 grosseiro 0,7229; CWE exact match 8,5%) e preditor trivial sempre-vulnerável (F1 0,697)
- Risco de contaminação: O resumo informa teste held-out fixo, mas não detalha deduplicação ou overlap; o risco residual de vazamento não é quantificado, e parte do ganho pode refletir aprendizado do formato de saída

## Aplicação
- Tarefa no Brasil: Triagem de vulnerabilidades em funções C/C++ de projetos open-source brasileiros ou pipelines CI/CD de PMEs, usando SLMs gratuitos com adapter LoRA treinado em corpus CWE-enriched derivado do DiverseVul.
- Recurso: GPU modesta ou CPU para inferência de modelos de 1-2B parâmetros, corpus DiverseVul/CWE-enriched, adapter LoRA por modelo e conjunto fixo de 200 amostras held-out para validação.
- Quando o ganho some: O ganho desaparece fora de C/C++ ou de classes CWE vistas no treino, quando há contaminação entre treino e teste, e quando o modelo precisa de acurácia de detecção real além de aprender o formato de saída; nenhum modelo supera F1 0.697 do preditor always-vulnerable.
- Alternativa simples: Usar GPT-4o-mini sem fine-tuning, que atinge F1 0.7229, ou análise estática tradicional como cppcheck e clang-tidy, sem custo de treino.

## Parecer
APTO (confiança média)

- Próximo passo verificável: Replicar o protocolo em 200 funções C/C++ brasileiras rotuladas, medir accuracy, CWE exact-match e BERTScore antes/depois do LoRA e concluir se o ganho de 15.4 pontos percentuais se reproduz; critério de sucesso é superar 63.6% de accuracy no conjunto local.

Feito: rodada 024 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: Replicar o protocolo em 200 funções C/C++ brasileiras rotuladas, medir accuracy, CWE exact-match e BERTScore antes/depois do LoRA e concluir se o ganho de 15.4 pontos percentuais se reproduz; critério de sucesso é superar 63.6% de accuracy no conjunto local.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.47034 (arXiv, 2026-12-29)
- https://arxiv.org/abs/2612.46551 (arXiv, 2026-12-29)
- https://arxiv.org/abs/2612.33432 (arXiv, 2026-12-20)
- https://arxiv.org/abs/2612.32045 (arXiv, 2026-12-19)
