# Observatório · rodada 032

Tema do refoco: RAG local barato
Gerado em: 2027-01-02 00:33:19 (Brasília)

## Sinal
- o sistema multi-agente colocou a fonte-alvo entre os 5 primeiros resultados em 70.6% dos casos (3 execuções), contra 31.1% do RAG convencional e 29.0% de agente único
- Fonte: https://arxiv.org/abs/2612.49463 — trecho conferido pelo código: "the system placed a target source among the first five results in 70.6% of cases across three runs. Conventional retrieval-augmented generation achieved 31.1%"

## Consistência
consistente dentro do benchmark controlado de 193 perguntas elegíveis em 3 execuções; o ganho se explica pela combinação de agentes e intercalação de resultados por fonte, não por melhoria de segurança ou tempo de revisão medidos

## Ponte para o Brasil
Adoção viável em escritórios de inspeção NR-13 no Brasil: documentos em português, máquinas locais e volume pequeno (dezenas de laudos por cliente); o ganho de retrieval multi-agente pode reduzir busca manual em normas e relatórios, mas depende de modelo local com bom português.

## Quem paga
- Quem paga: Engenheiros de integridade mecânica em plantas químicas e refinarias brasileiras que revisam laudos, normas e relatórios de incidente.
- Por que pagaria (hipótese): Porque o sistema multi-agente elevou de 31,1% para 70,6% a taxa de fonte-alvo entre os 5 primeiros resultados, reduzindo busca manual em documentos técnicos.
- Alternativa paga: MonoChat, base de conhecimento de IA com RAG para chatbots e fluxos de agentes.
- Preço publicado: US$ 150 de crédito MonoChat para o primeiro mês de Growth.
- Fonte: https://monochat.ai/pt/features/ai-knowledge-base — trecho conferido pelo código: "O seu primeiro mês de Growth é por nossa conta: US$ 150 de crédito MonoChat, sem cartão de crédito."

## Peça aberta para teste local
- Peça técnica: Marker-Inc-Korea/AutoRAG (https://github.com/Marker-Inc-Korea/AutoRAG)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2027-01-01, 6468 estrelas

## Contraprova
Não há evidência de uso no Brasil; a fonte é química nos EUA e o benchmark é em inglês. MonoChat oferece RAG pago em nuvem (US$ 150 de crédito no primeiro mês do plano Growth), enquanto AutoRAG roda 100% local sem API paga.

## Direção
APTO para teste local

- Pergunta verificável: Em 20 perguntas sobre prazos de re-inspeção NR-13, o AutoRAG local coloca a fonte-alvo (laudo ou norma) entre os 5 primeiros resultados em pelo menos 60% dos casos em 3 execuções?
- Próximo passo verificável: Clonar AutoRAG (Apache-2.0), indexar 50 laudos NR-13 em português e rodar as 20 perguntas com fonte-alvo conhecida; critério de conclusão: hit@5 ≥ 60% em 3 execuções.

Feito: rodada 032 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Clonar AutoRAG (Apache-2.0), indexar 50 laudos NR-13 em português e rodar as 20 perguntas com fonte-alvo conhecida; critério de conclusão: hit@5 ≥ 60% em 3 execuções.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.49463 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.48742 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47513 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47207 (arXiv, 2026-12-29)
- https://monochat.ai/pt/features/ai-knowledge-base (Página web, sem data)
- https://www.mochii.ai/pt/features/knowledge-base (Página web, sem data)
- https://docsbot.ai/pt (Página web, sem data)
- https://github.com/Marker-Inc-Korea/AutoRAG (GitHub, 2027-01-01)
- https://github.com/u14app/neo-chat (GitHub, 2027-01-01)
