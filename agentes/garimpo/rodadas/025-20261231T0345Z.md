# Garimpo · rodada 025

Tema do refoco: agentes e multiagentes
Gerado em: 2026-12-31 00:45:00 (Brasília)

Descoberta: Framework multi-agente que simula mundos interativos e evolutivos com LLM, útil para estudar como agentes autônomos negociam e reagem em cenários dinâmicos sem expor dados reais.

## Problema
- Problema: Escritórios de advocacia e departamentos jurídicos no Brasil precisam treinar estratégias de negociação e mediação antes de audiências, mas não têm ambiente seguro e barato para simular múltiplas personalidades e cenários sem vazar informações sensíveis de clientes.
- Fonte: https://github.com/ZJU-LLMs/OpenStory — trecho conferido pelo código: "An LLM-powered multi-agent framework for simulating interactive, evolving story worlds"

## Quem paga
- Quem paga: Escritórios de advocacia trabalhista de médio porte em São Paulo com volume recorrente de atendimentos
- Por que pagaria (hipótese): Precisam treinar estratégias de negociação e mediação antes de audiências sem vazar dados sensíveis de clientes
- Alternativa paga: Agente de WhatsApp com IA (plataforma semipronta + modelo de linguagem + integrações comuns)
- Preço publicado: R$ 8.000 – R$ 25.000 implementação; R$ 800 – R$ 2.500 operação mensal
- Fonte: https://algoritmodiario.com/quanto-custa-agente-de-ia-2026 — trecho conferido pelo código: "R$ 8.000 – R$ 25.000 R$ 800 – R$ 2.500 PMEs com 200+ atendimentos/mês"

## Vantagem
- Alternativa simples: Hoje o treino se faz com role-play entre advogados ou com casos anônimos discutidos em equipe, sem simulação de múltiplas personalidades em paralelo.
- Vantagem concreta: OpenStory permite rodar cenários multi-agente com personagens configuráveis via YAML, mantendo dados sensíveis fora do ambiente e repetindo rodadas para medir variação de estratégia.
- Maior risco: A execução depende de um modelo compatível com OpenAI e de configuração local de portas e YAML, o que exige suporte técnico e pode limitar adoção imediata.

## Viabilidade
- Peça técnica: ZJU-LLMs/OpenStory (https://github.com/ZJU-LLMs/OpenStory)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2026-08-19, 462 estrelas
- Execução: misto
- Requisitos: Python; configurar modelo compatível com OpenAI em examples/WestWorld/configs/models_config.yaml; usar portas 8000 e 8100; não rodar Western World e Red Chamber simultaneamente
- Menor versão para uma pessoa: A menor versão roda o framework Python localmente e usa um modelo OpenAI-compatible externo para simular agentes em cenários de negociação.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 50 cenários sintéticos de negociação trabalhista (reclamante, reclamada e mediador) com parâmetros variáveis de humor, histórico e valor em disputa, gerados localmente
- Saída esperada: transcrição completa da negociação simulada com decisões de cada agente por turno e resultado final (acordo ou impasse)
- Métrica: taxa de acordo alcançado em cenários onde o modelo de referência (humano especialista) indicou que um acordo era viável
- Meta de sucesso: taxa de acordo >= 70% nos cenários viáveis
- Limite de reprovação: taxa de acordo < 50% nos cenários viáveis

## Decisão
Decisão: APTO

- Motivo: O nicho de escritórios de advocacia trabalhista em São Paulo tem demanda real de treino de negociação sem vazar dados, e o experimento tem meta mensurável (taxa de acordo >=70%) com limite de descarte (<50%).
- Próximo passo verificável: Configurar o framework Python localmente com um modelo OpenAI-compatible, gerar os 50 cenários sintéticos de negociação trabalhista e executar as simulações, concluindo quando a taxa de acordo for calculada e comparada com a meta de 70%.

Feito: rodada 025 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Configurar o framework Python localmente com um modelo OpenAI-compatible, gerar os 50 cenários sintéticos de negociação trabalhista e executar as simulações, concluindo quando a taxa de acordo for calculada e comparada com a meta de 70%.

## Páginas abertas nesta rodada
- https://github.com/ZJU-LLMs/OpenStory (GitHub, 2026-08-19)
- https://github.com/autogluon/autogluon-assistant (GitHub, 2026-09-01)
- https://github.com/nlpodyssey/openai-agents-go (GitHub, 2026-11-28)
- https://github.com/AIFrontierLab/AgentArk (GitHub, 2026-10-29)
- https://algoritmodiario.com/quanto-custa-agente-de-ia-2026 (Página web, sem data)
