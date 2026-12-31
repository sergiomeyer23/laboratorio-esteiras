# Observatório · rodada 026

Tema do refoco: RAG local barato
Gerado em: 2026-12-31 18:26:15 (Brasília)

## Sinal
- On-time answer rate sobe de 39.9% para 56.1% (ganho de 16.2 pp) com ReTempo versus LangChain mesmo quando LangChain compartilha retrieval; speedup médio de 1.76x em três modelos de geração.
- Fonte: https://arxiv.org/abs/2612.47942 — trecho conferido pelo código: "raises the on-time answer rate from 39.9% to 56.1%"

## Consistência
Pontual e condicionado: medido em índice de 10 milhões de vetores com retrieval em hardware físico e replay de trace de computação do modelo, não em ambiente local barato sem servidor dedicado; o ganho vem de agendamento deadline-aware e divisão CPU/DPU, não de redução de custo.

## Ponte para o Brasil
Advogados brasileiros precisam de sigilo profissional (OAB) e muitos escritórios pequenos não têm GPU nem budget para API paga; máquina típica é notebook com 8-16 GB RAM e CPU x86.

## Quem paga
- Quem paga: escritórios de advocacia de médio porte que precisam responder clientes sobre processos com base em documentos internos sob LGPD
- Por que pagaria (hipótese): dados processuais são sensíveis e não podem ser enviados a APIs externas; um RAG local evita vazamento e atende prazos processuais
- Alternativa paga: MonoChat Growth (base de conhecimento com RAG e VectorDB)
- Preço publicado: US$ 150 de crédito para o primeiro mês de Growth
- Fonte: https://monochat.ai/pt/features/ai-knowledge-base — trecho conferido pelo código: "O seu primeiro mês de Growth é por nossa conta: US$ 150 de crédito MonoChat, sem cartão de crédito."

## Peça aberta para teste local
- Peça técnica: Marker-Inc-Korea/AutoRAG (https://github.com/Marker-Inc-Korea/AutoRAG)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2026-12-31, 6437 estrelas

## Contraprova
Não há evidência de escritório brasileiro usando DPU ou serving deadline-aware como ReTempo; AutoRAG (Apache-2.0) já faz RAG local sem Docker, mas sem agendamento por prazo nem medição de on-time answer rate.

## Direção
DESCARTADO para teste local

- Pergunta verificável: Um notebook de 8 GB RAM rodando AutoRAG consegue responder em até 10 s sobre um corpus de 500 PDFs jurídicos em português sem API paga?
- Próximo passo verificável: Clonar AutoRAG, indexar 50 PDFs de contratos em português e medir tempo de resposta e acurácia em 20 perguntas; critério de conclusão é relatório com mediana de latência e taxa de acerto.

Feito: rodada 026 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Clonar AutoRAG, indexar 50 PDFs de contratos em português e medir tempo de resposta e acurácia em 20 perguntas; critério de conclusão é relatório com mediana de latência e taxa de acerto.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.48742 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47942 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47513 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47207 (arXiv, 2026-12-29)
- https://pt.fastbots.ai/knowledge-base-chatbot (Página web, sem data)
- https://fineguide.ai/pt/knowledge-base (Página web, sem data)
- https://monochat.ai/pt/features/ai-knowledge-base (Página web, sem data)
- https://github.com/Marker-Inc-Korea/AutoRAG (GitHub, 2026-12-31)
- https://github.com/u14app/neo-chat (GitHub, 2026-12-20)
