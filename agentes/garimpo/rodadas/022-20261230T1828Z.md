# Garimpo · rodada 022

Tema do refoco: agentes e multiagentes
Gerado em: 2026-12-30 15:28:57 (Brasília)

Descoberta: Framework Rust para workflows stateful multi-agent com persistência de sessão, roteamento condicional e pausas human-in-the-loop; serve para estudar automação de intake e aprovação de sinistros de seguros com LLM rodando localmente.

## Problema
- Problema: Seguradoras e corretoras brasileiras processam sinistros manualmente, com SLA de 30 dias exigido pela SUSEP, gerando backlog e custo operacional elevado.
- Fonte: https://github.com/a-agmon/rs-graph-llm — trecho conferido pelo código: "Production-style HTTP service: LLM-driven claim intake, conditional routing, human-in-the-loop approval"

## Quem paga
- Quem paga: Corretoras de seguros brasileiras com alto volume de sinistros
- Por que pagaria (hipótese): para reduzir backlog e cumprir o SLA de 30 dias da SUSEP sem ampliar equipe
- Alternativa paga: Tolky Starter ou Professional para atendimento automatizado
- Preço publicado: Starter R$ 500/mês; Professional R$ 2.500/mês
- Fonte: https://tolky.to/blog/quanto-custa-implementar-agente-ia-empresa-guia-custos-2026 — trecho conferido pelo código: "Starter R$ 500/mês 500/mês R$ 1,00 2 usuários, WhatsApp incluso"

## Vantagem
- Alternativa simples: Hoje as corretoras processam sinistros manualmente, com backlog e risco de estourar o SLA de 30 dias exigido pela SUSEP, sem persistência de estado nem pausas para aprovação humana rastreáveis.
- Vantagem concreta: O framework Rust roda localmente sem API paga, combinando intake com LLM, roteamento condicional e human-in-the-loop com persistência de sessão, permitindo medir redução de backlog e cumprimento do SLA de 30 dias em sinistros de alto volume.
- Maior risco: Maior risco é a adoção de Rust em equipes acostumadas a Python e a dependência de integração com LLM local e manutenção de um projeto com 398 estrelas e licença MIT.

## Viabilidade
- Peça técnica: a-agmon/rs-graph-llm (https://github.com/a-agmon/rs-graph-llm)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-10-21, 398 estrelas
- Execução: misto
- Requisitos: Rust toolchain e crates do repositório; feature opcional rig para integração LLM; serviço HTTP de sinistros e persistência de sessão em banco conforme esquema citado; provedor LLM externo não especificado no conteúdo
- Menor versão para uma pessoa: A menor versão roda o framework Rust localmente com exemplos progressivos e orquestração de grafo, enquanto o intake com LLM usa a integração opcional rig e depende de um serviço/modelo externo
- Prazo (estimativa): 4 semana(s)

## Experimento
- Entrada: 500 sinistros sintéticos (apólice, descrição do evento, documentos anexos) gerados com faker e templates públicos de seguros, sem dados reais de clientes
- Saída esperada: classificação do sinistro (aprovar/rejeitar/encaminhar) com roteamento condicional e registro de pausa human-in-the-loop quando aplicável
- Métrica: percentual de sinistros processados dentro do SLA de 30 dias exigido pela SUSEP
- Meta de sucesso: >= 80% dos 500 sinistros resolvidos em até 30 dias
- Limite de reprovação: < 60% dos 500 sinistros resolvidos em até 30 dias reprova a proposta

## Decisão
Decisão: APTO

- Motivo: Proposta ancora em nicho concreto (corretoras de seguros brasileiras com alto volume de sinistros), cita alternativa paga com preço publicado (Tolky Starter R$ 500/mês; Professional R$ 2.500/mês), define execução mista com requisitos explícitos e experimento mensurável com meta >= 80% dos 500 sinistros resolvidos em até 30 dias.
- Próximo passo verificável: Implementar a menor versão do framework Rust localmente com os exemplos progressivos e orquestração de grafo, gerar os 500 sinistros sintéticos com faker e templates públicos de seguros, executar o intake com LLM via integração opcional rig e medir o percentual de sinistros resolvidos dentro do SLA de 30 dias; conclusão quando o relatório mostrar >= 80% dentro do prazo ou < 60% reprovando a proposta.

Feito: rodada 022 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Implementar a menor versão do framework Rust localmente com os exemplos progressivos e orquestração de grafo, gerar os 500 sinistros sintéticos com faker e templates públicos de seguros, executar o intake com LLM via integração opcional rig e medir o percentual de sinistros resolvidos dentro do SLA de 30 dias; conclusão quando o relatório mostrar >= 80% dentro do prazo ou < 60% reprovando a proposta.

## Páginas abertas nesta rodada
- https://github.com/ZJU-LLMs/OpenStory (GitHub, 2026-08-19)
- https://github.com/a-agmon/rs-graph-llm (GitHub, 2026-10-21)
- https://github.com/autogluon/autogluon-assistant (GitHub, 2026-09-01)
- https://github.com/nlpodyssey/openai-agents-go (GitHub, 2026-11-28)
- https://gruponinja.com.br/blog/quanto-custa-um-agente-de-ia (Página web, sem data)
- https://tolky.to/blog/quanto-custa-implementar-agente-ia-empresa-guia-custos-2026 (Página web, sem data)
