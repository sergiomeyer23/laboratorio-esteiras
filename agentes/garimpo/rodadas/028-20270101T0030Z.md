# Garimpo · rodada 028

Tema do refoco: agentes e multiagentes
Gerado em: 2026-12-31 21:30:13 (Brasília)

Descoberta: O repositório implementa o benchmark do artigo da ICML 2025 sobre atribuição automática de falhas em sistemas multiagentes, servindo para estudar como identificar qual agente e em qual passo uma tarefa falhou.

## Problema
- Problema: Empresas brasileiras que operam chatbots e fluxos multiagentes de atendimento (bancos, e-commerce, telefonia) gastam horas depurando manualmente logs para descobrir qual agente causou um erro na jornada do cliente.
- Fonte: https://github.com/ag2ai/Agents_Failure_Attribution — trecho conferido pelo código: "Given a failed task, the goal failure attribution is to automatically identify the agent and step responsible for the failure."

## Quem paga
- Quem paga: Bancos e fintechs brasileiras que operam chatbots de atendimento multiagente no WhatsApp e precisam depurar falhas de jornada
- Por que pagaria (hipótese): Porque a depuração manual de logs multiagentes consome horas de engenharia e atrasa correções em fluxos de atendimento ao cliente
- Alternativa paga: Agente de WhatsApp com IA em plataforma semipronta com modelo de linguagem e integrações comuns
- Preço publicado: R$ 8.000 – R$ 25.000 de implementação e R$ 800 – R$ 2.500 de operação mensal
- Fonte: https://algoritmodiario.com/quanto-custa-agente-de-ia-2026 — trecho conferido pelo código: "Agente de WhatsApp com IA Plataforma semipronta + modelo de linguagem + integrações comuns R$ 8.000 – R$ 25.000 R$ 800 – R$ 2.500 PMEs com 200+ atendimentos/mês"

## Vantagem
- Alternativa simples: Hoje a equipe de operações lê logs e traça manualmente qual agente falhou em cada jornada, consumindo horas por incidente.
- Vantagem concreta: O benchmark automatiza a identificação do agente e do passo decisivo do erro, reduzindo a depuração manual e acelerando a iteração do sistema multiagente.
- Maior risco: Exige adaptação do stack local e anotações próprias para treinar ou avaliar o método, além de depender de logs estruturados compatíveis com o benchmark.

## Viabilidade
- Peça técnica: ag2ai/Agents_Failure_Attribution (https://github.com/ag2ai/Agents_Failure_Attribution)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-10-30, 399 estrelas
- Execução: não documentado
- Requisitos: não documentado no trecho fornecido (menciona método AutoFA e modelos, sem detalhar dependências)
- Menor versão para uma pessoa: A menor versão executa o benchmark Who&When para atribuir falhas em trajetórias multiagente, usando o método AutoFA e anotações de agente e passo responsáveis.
- Prazo (estimativa): 4 semana(s)

## Experimento
- Entrada: Subset público de 20 tarefas anotadas do benchmark Who&When (Hugging Face) com trajetórias multiagentes falhas
- Saída esperada: Agente responsável e passo decisivo identificados para cada tarefa, com explicação em linguagem natural
- Métrica: Acurácia de atribuição conjunta de agente e passo decisivo
- Meta de sucesso: Acurácia >= 80% nas 20 tarefas do subset público
- Limite de reprovação: Acurácia < 60% nas 20 tarefas do subset público

## Decisão
Decisão: APTO

- Motivo: Meta realista e entrada pública verificável com critério de sucesso definido
- Próximo passo verificável: Baixar o subset público de 20 tarefas anotadas do Who&When no Hugging Face e executar o benchmark AutoFA medindo acurácia de atribuição conjunta; conclusão quando acurácia >= 80%

Feito: rodada 028 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Baixar o subset público de 20 tarefas anotadas do Who&When no Hugging Face e executar o benchmark AutoFA medindo acurácia de atribuição conjunta; conclusão quando acurácia >= 80%

## Páginas abertas nesta rodada
- https://github.com/ag2ai/Agents_Failure_Attribution (GitHub, 2026-10-30)
- https://github.com/autogluon/autogluon-assistant (GitHub, 2026-09-01)
- https://github.com/nlpodyssey/openai-agents-go (GitHub, 2026-11-28)
- https://github.com/AIFrontierLab/AgentArk (GitHub, 2026-10-29)
- https://gruponinja.com.br/blog/quanto-custa-um-agente-de-ia (Página web, sem data)
- https://algoritmodiario.com/quanto-custa-agente-de-ia-2026 (Página web, sem data)
- https://www.retellai.com/pt/blog/ai-voice-agent-pricing-full-cost-breakdown-platform-comparison-roi-analysis (Página web, sem data)
