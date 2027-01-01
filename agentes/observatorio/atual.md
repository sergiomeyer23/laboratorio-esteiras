# Observatório · rodada 029

Tema do refoco: RAG local barato
Gerado em: 2027-01-01 15:53:34 (Brasília)

## Sinal
- CIH-Shield reduz excesso de custo de saida em 23%-46% sob ataques overt e 5,6%-10,4% sob ataques covert RL, triando contextos em 95 ms.
- Fonte: https://arxiv.org/abs/2612.50090 — trecho conferido pelo código: "It reduces excess output cost by 23%-46% under overt cost and answer-poisoning attacks, and by 5.6%-10.4% under covert RL attacks."

## Consistência
Consistente para ataques overt, com ganho mais modesto sob ataques covert RL; o mesmo sinal de prefill e usado como defesa com limiares calibrados em dados benignos.

## Ponte para o Brasil
Adoção viável em escritórios de advocacia de médio porte (10-50 advogados) com corpus jurídico em português, desde que a triagem de 95 ms rode em CPU local sem GPU dedicada.

## Quem paga
- Quem paga: Empresas brasileiras de médio e grande porte com atendimento ao cliente via WhatsApp e base de conhecimento interna
- Por que pagaria (hipótese): Porque 72% delas planejam implementar IA conversacional e precisam de respostas baseadas em documentos proprietários com custo controlado e sem depender de API paga
- Alternativa paga: Fineguide e DocsBot, SaaS de chatbot com base de conhecimento treinada em documentos próprios
- Preço publicado: não apurado (nenhum preço publicado nas fontes abertas)
- Fonte: https://autoomatic.app/insights/como-criar-um-chatbot-com-ia-que-responde-so-pelos-seus-docs — trecho conferido pelo código: "72% das empresas brasileiras de medio e grande porte planejam implementar alguma forma de IA conversacional ate o final de 2025"

## Peça aberta para teste local
- Peça técnica: Marker-Inc-Korea/AutoRAG (https://github.com/Marker-Inc-Korea/AutoRAG)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2027-01-01, 6464 estrelas

## Contraprova
Fineguide e DocsBot são SaaS de chatbot com base própria, mas sem preço publicado nas fontes abertas; AutoRAG (Apache-2.0) já oferece RAG local gratuito, reduzindo a urgência de pagar por defesa anti-custo.

## Direção
APTO para teste local

- Pergunta verificável: O CIH-Shield tria contextos em 95 ms em hardware típico de escritório brasileiro (CPU, sem GPU) com corpus jurídico em português?
- Próximo passo verificável: Instalar AutoRAG localmente, injetar um passage envenenado em um corpus jurídico em PT-BR e medir tempo de triagem e redução de custo de saída; conclusão se a triagem ficar em 95 ms ou menos em CPU.

Feito: rodada 029 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Instalar AutoRAG localmente, injetar um passage envenenado em um corpus jurídico em PT-BR e medir tempo de triagem e redução de custo de saída; conclusão se a triagem ficar em 95 ms ou menos em CPU.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.50090 (arXiv, 2026-12-31)
- https://arxiv.org/abs/2612.49463 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.48742 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47513 (arXiv, 2026-12-30)
- https://fineguide.ai/pt/knowledge-base (Página web, sem data)
- https://docsbot.ai/pt (Página web, sem data)
- https://autoomatic.app/insights/como-criar-um-chatbot-com-ia-que-responde-so-pelos-seus-docs (Página web, sem data)
- https://github.com/Marker-Inc-Korea/AutoRAG (GitHub, 2027-01-01)
- https://github.com/u14app/neo-chat (GitHub, 2027-01-01)
