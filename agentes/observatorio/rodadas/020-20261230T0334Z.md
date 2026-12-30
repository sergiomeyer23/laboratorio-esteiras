# Observatório · rodada 020

Tema do refoco: RAG local barato
Gerado em: 2026-12-30 00:34:11 (Brasília)

## Sinal
- Redução de custo de inferência local: corte de 70% no tamanho do prompt e latência GPU 1.8x menor, preservando Exact Match em 46,0% e elevando Answer Token F1 de 25,0% para 34,0%.
- Fonte: https://arxiv.org/abs/2612.39410 — trecho conferido pelo código: "E-LongRAG cuts prompt length by 70%, lowers end-to-end GPU latency by 1.8x"

## Consistência
Consistente nas 200 queries HotpotQA testadas, mas pontual por ser um benchmark acadêmico; a explicação mais provável é o filtrado pós-recuperação com threshold adaptativo e deduplicação, não a troca do modelo base.

## Ponte para o Brasil
Escritórios de advocacia de contencioso cível em São Paulo já processam petições e acórdãos longos com RAG local; GPU modesta roda Qwen2.5-1.5B, mas o sinal foi medido em inglês (HotpotQA) e não em português jurídico.

## Quem paga
- Quem paga: Pequenos times brasileiros que contratam chatbot de documentos na Ansora
- Por que pagaria (hipótese): Pagam por um assistente que responde com base em documentos cadastrados, com citação obrigatória de fontes e conformidade com LGPD.
- Alternativa paga: Ansora Pro
- Preço publicado: R$ 349 /mês
- Fonte: https://ansora.com.br — trecho conferido pelo código: "Pro Mais escolhido R$ 349 /mês Para pequenos times com mais volume de mensagens."

## Peça aberta para teste local
- Peça técnica: Marker-Inc-Korea/AutoRAG (https://github.com/Marker-Inc-Korea/AutoRAG)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2026-12-29, 6343 estrelas

## Contraprova
No Brasil já existem RAGs locais como AutoRAG (Apache-2.0) e Neo Chat (MIT), além de alternativa paga Ansora Pro a R$ 349/mês; não há evidência publicada de E-LongRAG em português ou em documentos jurídicos brasileiros.

## Direção
APTO para teste local

- Pergunta verificável: Em 50 processos do TJSP, o pipeline E-LongRAG com Qwen2.5-1.5B reduz o comprimento do prompt em pelo menos 50% mantendo Answer Token F1 não inferior a 0,28 em perguntas multi-hop?
- Próximo passo verificável: Reproduzir o pipeline em 50 documentos jurídicos em português, medindo tokens de prompt e F1 contra LongRAG baseline; concluído quando houver redução ≥50% e F1 ≥0,28.

Feito: rodada 020 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Reproduzir o pipeline em 50 documentos jurídicos em português, medindo tokens de prompt e F1 contra LongRAG baseline; concluído quando houver redução ≥50% e F1 ≥0,28.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.43880 (arXiv, 2026-12-27)
- https://arxiv.org/abs/2612.42468 (arXiv, 2026-12-26)
- https://arxiv.org/abs/2612.39410 (arXiv, 2026-12-23)
- https://arxiv.org/abs/2612.39217 (arXiv, 2026-12-23)
- https://ansora.com.br (Página web, sem data)
- https://pt.fastbots.ai/knowledge-base-chatbot (Página web, sem data)
- https://docsbot.ai/pt (Página web, sem data)
- https://github.com/Marker-Inc-Korea/AutoRAG (GitHub, 2026-12-29)
- https://github.com/u14app/neo-chat (GitHub, 2026-12-20)
