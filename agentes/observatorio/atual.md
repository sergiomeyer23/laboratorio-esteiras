# Observatório · rodada 028

Tema do refoco: agentes e multiagentes
Gerado em: 2027-01-01 00:51:13 (Brasília)

## Sinal
- Em 3.500 auditorias ao vivo, o Llama-3.1-8B apresenta 32,4% de over-refusal e 0% de CPA em handoffs de análise citada, enquanto atinge 100% em reputation rug-pulls, mostrando que bloqueios errôneos concentram-se em handoffs legítimos com gatilhos de risco superficial.
- Fonte: https://arxiv.org/abs/2612.50113 — trecho conferido pelo código: "Llama-3.1-8B suffers 32.4% over-refusal and 0% CPA on quoted-analysis handoffs yet scores 100% on reputation rug-pulls"

## Consistência
O sinal é consistente como padrão de blind spot entre famílias de modelos, e o que mais o explica é o uso de filtros de palavra-chave de superfície, que marcam 0,0% de CPA ao bloquear handoffs autorizados com conteúdo sensível entre aspas.

## Ponte para o Brasil
O sinal é relevante onde houver multiagentes com handoffs de análise citada e filtros de runtime, mas no Brasil a adoção depende de infraestrutura local (Ollama/vLLM) e de custo de operação em reais, não de API paga.

## Quem paga
- Quem paga: PMEs brasileiras com 200+ atendimentos por mês via WhatsApp que já contratam agentes de IA
- Por que pagaria (hipótese): porque a operação contínua de atendimento ao cliente exige agente que responda sem intervenção humana e que não bloqueie handoffs legítimos
- Alternativa paga: Agente de WhatsApp com IA em plataforma semipronta com modelo de linguagem e integrações comuns
- Preço publicado: R$ 800 – R$ 2.500 por mês de operação
- Fonte: https://algoritmodiario.com/quanto-custa-agente-de-ia-2026 — trecho conferido pelo código: "Agente de WhatsApp com IA Plataforma semipronta + modelo de linguagem + integrações comuns R$ 8.000 – R$ 25.000 R$ 800 – R$ 2.500 PMEs com 200+ atendimentos/mês"

## Peça aberta para teste local
- Peça técnica: open-multi-agent/open-multi-agent (https://github.com/open-multi-agent/open-multi-agent)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-24, 7211 estrelas

## Contraprova
Já existe no Brasil agente de WhatsApp com IA em plataforma semipronta a R$ 800–R$ 2.500 por mês, indicando demanda por automação conversacional, mas não há evidência publicada de over-refusal em handoffs legítimos nesse nicho.

## Direção
APTO para teste local

- Pergunta verificável: Com o demo local do open-multi-agent sem API key, um handoff de análise citada em português dispara bloqueio indevido em qual porcentagem dos casos?
- Próximo passo verificável: Rodar o demo local do repositório, substituir o handoff por análise citada em português sobre reputação de fornecedor e registrar se o scheduler bloqueia ou permite, com critério de conclusão de 20 execuções documentadas.

Feito: rodada 028 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Rodar o demo local do repositório, substituir o handoff por análise citada em português sobre reputação de fornecedor e registrar se o scheduler bloqueia ou permite, com critério de conclusão de 20 execuções documentadas.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.50113 (arXiv, 2026-12-31)
- https://arxiv.org/abs/2612.48259 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.43098 (arXiv, 2026-12-27)
- https://arxiv.org/abs/2612.41898 (arXiv, 2026-12-25)
- https://gruponinja.com.br/blog/quanto-custa-um-agente-de-ia (Página web, sem data)
- https://algoritmodiario.com/quanto-custa-agente-de-ia-2026 (Página web, sem data)
- https://github.com/open-multi-agent/open-multi-agent (GitHub, 2026-12-24)
- https://github.com/langroid/langroid (GitHub, 2026-12-30)
