# Garimpo · rodada 032

Tema do refoco: RAG local barato
Gerado em: 2027-01-01 21:44:16 (Brasília)

Descoberta: O repositório executa RAG agêntico local com Ollama e LanceDB para perguntar documentos; serve de estudo para montar um assistente interno offline.

## Problema
- Problema: Escritórios contábeis pequenos no Brasil gastam tempo respondendo dúvidas repetidas sobre obrigações acessórias e documentos internos; o RAG local evita enviar dados sensíveis para APIs pagas, embora alternativas pagas como DocsBot e MonoChat existam sem preço mensal publicado nas fontes.
- Fonte: https://github.com/amscotti/local-LLM-with-RAG — trecho conferido pelo código: "We use Ollama to create embeddings with nomic-embed-text stored in LanceDB for vector search."

## Quem paga
- Quem paga: Escritórios contábeis pequenos que lidam com obrigações acessórias e documentos internos sensíveis.
- Por que pagaria (hipótese): Eles precisam responder perguntas repetitivas da equipe sem enviar dados sensíveis para APIs pagas externas.
- Alternativa paga: MonoChat, base de conhecimento de IA para treinar chatbot com documentos.
- Preço publicado: US$ 150 de crédito para o primeiro mês de Growth.
- Fonte: https://monochat.ai/pt/features/ai-knowledge-base — trecho conferido pelo código: "O seu primeiro mês de Growth é por nossa conta: US$ 150 de crédito MonoChat, sem cartão de crédito."

## Vantagem
- Alternativa simples: Hoje, funcionários de escritórios contábeis pequenos consultam documentos internos e respondem dúvidas repetidas manualmente, possivelmente com busca simples ou perguntando a colegas.
- Vantagem concreta: Para escritórios contábeis pequenos, o repositório permite perguntar documentos localmente com Ollama e LanceDB, evitando enviar dados sensíveis para APIs pagas, enquanto o agente decide quando buscar.
- Maior risco: O maior risco é depender de modelos Ollama com suporte confiável a tool calling e de baixar modelos na primeira execução, além de o projeto ser um sandbox experimental.

## Viabilidade
- Peça técnica: amscotti/local-LLM-with-RAG (https://github.com/amscotti/local-LLM-with-RAG)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-07-11, 290 estrelas
- Execução: local
- Requisitos: Ollama 0.13.5 ou superior, UV, Python, modelo com suporte a tool calling, download inicial dos modelos do Ollama e bibliotecas Pydantic AI, LanceDB e MarkItDown
- Menor versão para uma pessoa: Clonar o repositório, rodar uv sync e iniciar o Streamlit local para selecionar modelo e pasta de documentos e conversar com eles.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 20 perguntas sintéticas sobre obrigações acessórias (10 que exigem consulta ao documento, 10 gerais), baseadas em manuais públicos da Receita Federal/SPED.
- Saída esperada: Respostas geradas pelo agente com indicação de quando buscou documentos e trecho recuperado.
- Métrica: Taxa de acerto nas respostas e taxa de decisão correta de buscar documentos (tool calling).
- Meta de sucesso: Acerto >= 80% e decisão correta de busca >= 80%.
- Limite de reprovação: Acerto < 60% ou decisão correta de busca < 60%.

## Decisão
Decisão: APTO

- Motivo: Experimento proposto é viável com métricas claras e ambiente local executável.
- Próximo passo verificável: Clonar o repositório, rodar uv sync e iniciar o Streamlit local com 20 perguntas sintéticas sobre obrigações acessórias, registrando taxa de acerto >=80% e decisão correta de busca >=80%.

Feito: rodada 032 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Clonar o repositório, rodar uv sync e iniciar o Streamlit local com 20 perguntas sintéticas sobre obrigações acessórias, registrando taxa de acerto >=80% e decisão correta de busca >=80%.

## Páginas abertas nesta rodada
- https://github.com/software-mansion-labs/react-native-rag (GitHub, 2026-11-19)
- https://github.com/amscotti/local-LLM-with-RAG (GitHub, 2026-07-11)
- https://github.com/tg-prplx/vellium (GitHub, 2026-12-29)
- https://github.com/microsoft-foundry/Foundry-Local-Lab (GitHub, 2026-12-20)
- https://docsbot.ai/pt (Página web, sem data)
- https://monochat.ai/pt/features/ai-knowledge-base (Página web, sem data)
- https://www.jotform.com/pt/ai/agents/chatbot-base-de-conhecimento (Página web, sem data)
