# Garimpo · rodada 026

Tema do refoco: RAG local barato
Gerado em: 2026-12-31 15:43:00 (Brasília)

Descoberta: O repositório implementa um sistema RAG local-first com Web UI, Qdrant e Ollama/OpenAI, servindo para estudar auto-hospedagem de conhecimento documental sem depender de APIs pagas.

## Problema
- Problema: Escritórios de advocacia e contabilidade no Brasil precisam consultar contratos e políticas internas com privacidade, sem enviar dados confidenciais para serviços de IA pagos na nuvem.
- Fonte: https://github.com/veyliss/ai-localbase — trecho conferido pelo código: "支持 TXT、Markdown、PDF、xlsx、csv 文件上传与解析"

## Quem paga
- Quem paga: Escritórios de advocacia e contabilidade no Brasil que lidam com contratos e políticas internas confidenciais
- Por que pagaria (hipótese): Precisam consultar documentos sigilosos sem enviar dados para APIs de IA pagas na nuvem, preservando privacidade e conformidade com a LGPD
- Alternativa paga: MonoChat (base de conhecimento com IA SaaS)
- Preço publicado: US$150 de crédito para o primeiro mês do plano Growth, sem cartão de crédito
- Fonte: https://monochat.ai/pt/features/ai-knowledge-base — trecho conferido pelo código: "O seu primeiro mês de Growth é por nossa conta: US$ 150 de crédito MonoChat, sem cartão de crédito."

## Vantagem
- Alternativa simples: Hoje o profissional busca manualmente em pastas e contratos ou cola trechos em um chatbot na nuvem, expondo dados confidenciais
- Vantagem concreta: Permite busca semântica e perguntas sobre contratos e políticas internas sem enviar documentos para APIs pagas, mantendo os dados no servidor local
- Maior risco: Exige manter infraestrutura local (Docker, Qdrant e modelos) e pode ter menor qualidade de respostas com modelos locais menores

## Viabilidade
- Peça técnica: veyliss/ai-localbase (https://github.com/veyliss/ai-localbase)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-11-29, 398 estrelas
- Execução: misto
- Requisitos: Docker Compose recomendado; backend Go + Gin, frontend React + Vite + TypeScript, Qdrant e modelos via Ollama ou OpenAI Compatible API.
- Menor versão para uma pessoa: A menor versão usa Docker Compose para subir frontend, backend e Qdrant, configurando Ollama local para chat e embeddings.
- Prazo (estimativa): 1 semana(s)

## Experimento
- Entrada: 50 perguntas sintéticas sobre 20 contratos e políticas públicas fictícias (ex.: contratos de prestação de serviços), com respostas esperadas anotadas
- Saída esperada: respostas geradas pelo RAG local com citação do trecho do documento de origem
- Métrica: taxa de respostas corretas (acerto) sobre as 50 perguntas
- Meta de sucesso: acerto >= 80%
- Limite de reprovação: acerto < 60%

## Decisão
Decisão: APTO

- Motivo: Nicho concreto (escritórios de advocacia e contabilidade) com problema de privacidade/LGPD verificável e experimento com meta mensurável (acerto >= 80% em 50 perguntas)
- Próximo passo verificável: Subir o stack via Docker Compose com Ollama local, indexar os 20 contratos fictícios e rodar as 50 perguntas anotadas, registrando acerto por pergunta

Feito: rodada 026 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Subir o stack via Docker Compose com Ollama local, indexar os 20 contratos fictícios e rodar as 50 perguntas anotadas, registrando acerto por pergunta

## Páginas abertas nesta rodada
- https://github.com/veyliss/ai-localbase (GitHub, 2026-11-29)
- https://github.com/software-mansion-labs/react-native-rag (GitHub, 2026-11-19)
- https://github.com/amscotti/local-LLM-with-RAG (GitHub, 2026-07-11)
- https://github.com/KRLabsOrg/verbatim-rag (GitHub, 2026-12-03)
- https://autoomatic.app/insights/como-criar-um-chatbot-com-ia-que-responde-so-pelos-seus-docs (Página web, sem data)
- https://pt.fastbots.ai/knowledge-base-chatbot (Página web, sem data)
- https://monochat.ai/pt/features/ai-knowledge-base (Página web, sem data)
