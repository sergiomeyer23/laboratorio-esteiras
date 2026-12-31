# Observatório · rodada 025

Tema do refoco: agentes e multiagentes
Gerado em: 2026-12-31 15:42:17 (Brasília)

## Sinal
- Em perguntas multi-hop, solvers homogeneos com agregador superaram votacao por 9,2 pontos percentuais ao custo de 2,5 vezes.
- Fonte: https://arxiv.org/abs/2612.47592 — trecho conferido pelo código: "homogeneous solvers and an aggregator beat voting by 9.2 percentage points at 2.5 times the cost"

## Consistência
O sinal e pontual e depende da tarefa; a partir de esforco medio, nenhuma estrutura testada superou de forma confiavel a votacao em matematica ou perguntas.

## Ponte para o Brasil
Adoção local viável: o open-multi-agent roda self-hosted com Ollama/llama-server sem API paga, atendendo PMEs brasileiras que já contratam agentes de WhatsApp por R$ 8.000-25.000 de implementação e R$ 800-2.500 mensais.

## Quem paga
- Quem paga: PMEs brasileiras com 200+ atendimentos por mês via WhatsApp
- Por que pagaria (hipótese): Elas já compram automação de atendimento com IA para reduzir carga operacional, então um ganho de 9,2 pontos em perguntas multi-hop pode justificar o custo de 2,5 vezes se o volume for alto.
- Alternativa paga: Agente de WhatsApp com IA em plataforma semipronta com modelo de linguagem e integrações comuns
- Preço publicado: R$ 8.000 – R$ 25.000 de implementação e R$ 800 – R$ 2.500 de operação mensal
- Fonte: https://algoritmodiario.com/quanto-custa-agente-de-ia-2026 — trecho conferido pelo código: "Agente de WhatsApp com IA Plataforma semipronta + modelo de linguagem"

## Peça aberta para teste local
- Peça técnica: open-multi-agent/open-multi-agent (https://github.com/open-multi-agent/open-multi-agent)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-24, 7210 estrelas

## Contraprova
O ganho de 9,2 pontos ocorre apenas em multi-hop QA com esforço mínimo do gpt-5-nano; o próprio paper mostra que de esforço médio em diante nenhuma estrutura testada bate votação, e não há evidência publicada desse ganho em atendimento real em português.

## Direção
APTO para teste local

- Pergunta verificável: Em 32 pares de perguntas multi-hop em português sobre disponibilidade de profissionais e convênios em clínicas, solvers homogêneos com agregador superam votação por pelo menos 3 pontos percentuais?
- Próximo passo verificável: Clonar o repositório, rodar o demo local sem API key e adaptar o harness para 32 pares de perguntas em português comparando agregador versus votação, considerando concluído se a diferença for ≥3 pp com intervalo de confiança publicado.

Feito: rodada 025 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Clonar o repositório, rodar o demo local sem API key e adaptar o harness para 32 pares de perguntas em português comparando agregador versus votação, considerando concluído se a diferença for ≥3 pp com intervalo de confiança publicado.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.48259 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.47592 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.43098 (arXiv, 2026-12-27)
- https://arxiv.org/abs/2612.41898 (arXiv, 2026-12-25)
- https://gruponinja.com.br/blog/quanto-custa-um-agente-de-ia (Página web, sem data)
- https://algoritmodiario.com/quanto-custa-agente-de-ia-2026 (Página web, sem data)
- https://github.com/open-multi-agent/open-multi-agent (GitHub, 2026-12-24)
- https://github.com/langroid/langroid (GitHub, 2026-12-30)
