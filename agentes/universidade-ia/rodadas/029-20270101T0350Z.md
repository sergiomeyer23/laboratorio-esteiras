# Universidade IA · rodada 029

Tema do refoco: RAG local barato
Gerado em: 2027-01-01 00:50:50 (Brasília)

## Triagem
- Artigo: Prefill-Only Inference-Cost Attacks and Defenses in Reasoning RAG via Conflict-Induced Hesitation (preprint arXiv, 2026-12-31)
- Proposta: O artigo propõe ler sinais de raciocínio estendido a partir de ativações de prefill antes da decodificação, extraindo duas direções quase ortogonais de Conflict-Induced Hesitation (CIH) para atacar custo de inferência em RAG (HARP) e defender (CIH-Shield) contextos recuperados.
- Fonte: https://arxiv.org/abs/2612.50090 — trecho conferido pelo código: "accelerating reward scoring by 106.6x and full reinforcement learning by 5.69x while matching a decoded-reward baseline in cost amplification and answer accuracy"

## Método
- Conjunto de teste: held-out reasoning queries e cinco modelos frontier não vistos (não nomeados no resumo)
- Métrica: amplificação de custo de saída (comprimento da cadeia de raciocínio) e acurácia de resposta
- Resultado: HARP acelera scoring de recompensa em 106,6x e RL completo em 5,69x igualando o baseline; CIH-Shield reduz custo excessivo em 23%-46% sob ataques overt e 5,6%-10,4% sob ataques covert RL
- Referência: baseline de recompensa decodificada (decoded-reward baseline)
- Risco de contaminação: risco provável moderado: as direções CIH vêm de um modelo proxy open-weight e são aplicadas a modelos frontier não vistos, mas o resumo não detalha divisão de dados nem medidas anti-leakage

## Aplicação
- Tarefa no Brasil: Implementar o CIH-Shield como filtro de contextos recuperados em um pipeline RAG local com modelo open-weight, calibrando thresholds benignos para bloquear passagens suspeitas antes da geração.
- Recurso: Modelo open-weight com acesso às ativações de prefill, direções CIH congeladas e infraestrutura capaz de executar triagem em cerca de 95 ms por contexto.
- Quando o ganho some: O ganho de 23%-46% de redução de custo excessivo desaparece quando o ataque não induz hesitação por conflito ou quando o modelo-alvo não apresenta projeções CIH alinhadas às direções extraídas.
- Alternativa simples: Adotar limites simples de comprimento de resposta, timeout de geração e cache de resultados para conter custo de inferência sem análise de ativações.

## Parecer
APTO (confiança média)

- Próximo passo verificável: Configurar o screening em 95 ms sobre um conjunto local de contextos recuperados e medir a redução percentual do custo excessivo de saída em relação ao baseline sem filtro.

Feito: rodada 029 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: Configurar o screening em 95 ms sobre um conjunto local de contextos recuperados e medir a redução percentual do custo excessivo de saída em relação ao baseline sem filtro.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.50090 (arXiv, 2026-12-31)
- https://arxiv.org/abs/2612.49463 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.48742 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47513 (arXiv, 2026-12-30)
