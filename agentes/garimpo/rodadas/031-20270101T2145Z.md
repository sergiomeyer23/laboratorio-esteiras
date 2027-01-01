# Garimpo · rodada 031

Tema do refoco: agentes e multiagentes
Gerado em: 2027-01-01 18:45:03 (Brasília)

Descoberta: O repositório implementa um sistema multiagente que automatiza fluxos completos de machine learning multimodal, transformando dados brutos em soluções de ML sem intervenção humana; serve para estudar como agentes coordenam etapas de um pipeline de ML.

## Problema
- Problema: Cooperativas agropecuárias e pequenas indústrias brasileiras possuem dados operacionais (vendas, clima, estoque) mas não têm cientistas de dados nem orçamento para projetos sob medida, deixando análises preditivas sem execução.
- Fonte: https://github.com/autogluon/autogluon-assistant — trecho conferido pelo código: "automates end-to-end multimodal machine learning or deep learning workflows by transforming raw multimodal data into high-quality ML solutions with zero human intervention"

## Quem paga
- Quem paga: cooperativas agropecuárias e pequenas indústrias brasileiras com dados operacionais mas sem cientista de dados
- Por que pagaria (hipótese): para obter análises preditivas sem contratar cientista de dados nem pagar projetos sob medida
- Alternativa paga: Atendente.AI Starter (agente de IA para atendimento e automação)
- Preço publicado: R$ 99 /mês cobrado anualmente (Starter)
- Fonte: https://www.atendente.ai/precos — trecho conferido pelo código: "Starter O essencial para começar a atender com IA R$ 99 /mês cobrado anualmente"

## Vantagem
- Alternativa simples: Dados operacionais ficam em planilhas e análises preditivas não são executadas por falta de cientista de dados e orçamento.
- Vantagem concreta: O sistema automatiza todo o pipeline de ML multimodal a partir de dados brutos, sem intervenção humana, usando agentes LLM para coordenar etapas.
- Maior risco: Depende de provedores externos de LLM (OpenAI, Anthropic, Bedrock, SageMaker) e o chat mode não executa código; precisão não validada em dados agropecuários brasileiros.

## Viabilidade
- Peça técnica: autogluon/autogluon-assistant (https://github.com/autogluon/autogluon-assistant)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2026-09-01, 320 estrelas
- Execução: depende de serviço externo
- Requisitos: Python; provedor LLM externo (Bedrock, OpenAI, Anthropic ou SageMaker); interfaces CLI, Python API, WebUI ou MCP; container Docker anunciado como em breve
- Menor versão para uma pessoa: A menor versão funcional é o modo chat `mlzero chat`, que oferece orientação de ML sem execução de código usando um provedor LLM externo.
- Prazo (estimativa): 4 semana(s)

## Experimento
- Entrada: 150 linhas sintéticas de classificação binária com 6 atributos numéricos e categóricos, divididas em treino e teste
- Saída esperada: modelo treinado gerado pelo pipeline multiagente e previsões no conjunto de teste
- Métrica: acurácia do modelo no conjunto de teste, sem edição humana do código gerado
- Meta de sucesso: acurácia >= 80%
- Limite de reprovação: acurácia < 60% ou falha em gerar modelo executável

## Decisão
Decisão: DESCARTADO

- Motivo: O repositório depende de provedores externos de LLM pagos (OpenAI, Anthropic, Bedrock, SageMaker) e não roda localmente sem API paga, contrariando a diretriz de preferência por execução local; o chat mode sequer executa código e a alternativa paga citada (Atendente.AI) é de atendimento, não comparável ao problema de ML preditivo.
- Próximo passo verificável: Selecionar um repositório de agentes/multiagentes que execute localmente com modelo open-source (ex.: via Ollama) e reavaliar com o mesmo nicho de cooperativas agropecuárias, medindo acurácia >= 80% em 150 linhas sintéticas de classificação binária sem edição humana.

Feito: rodada 031 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Selecionar um repositório de agentes/multiagentes que execute localmente com modelo open-source (ex.: via Ollama) e reavaliar com o mesmo nicho de cooperativas agropecuárias, medindo acurácia >= 80% em 150 linhas sintéticas de classificação binária sem edição humana.

## Páginas abertas nesta rodada
- https://github.com/autogluon/autogluon-assistant (GitHub, 2026-09-01)
- https://github.com/nlpodyssey/openai-agents-go (GitHub, 2026-11-28)
- https://github.com/AIFrontierLab/AgentArk (GitHub, 2026-10-29)
- https://github.com/Luciole-Studio/Misaka-Agent (GitHub, 2026-12-31)
- https://gruponinja.com.br/blog/quanto-custa-um-agente-de-ia (Página web, sem data)
- https://www.atendente.ai/precos (Página web, sem data)
- https://tolky.to/blog/quanto-custa-implementar-agente-ia-empresa-guia-custos-2026 (Página web, sem data)
