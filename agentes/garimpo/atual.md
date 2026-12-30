# Garimpo · rodada 020

Tema do refoco: RAG local barato
Gerado em: 2026-12-29 23:42:12 (Brasília)

Descoberta: Servidor RAG local com busca híbrida BM25+veto e reranking cross-encoder, 13 ferramentas MCP e 33 tipos de arquivo, rodando em um processo Python com ChromaDB e FastEmbed embutidos, sem Docker nem API paga; serve de estudo para montar busca semântica offline sobre documentos técnicos e jurídicos.

## Problema
- Problema: Escritórios de advocacia de médio porte em São Paulo perdem horas localizando cláusulas e jurisprudência em milhares de PDFs de processos; soluções SaaS de base de conhecimento (Fineguide, MonoChat) enviam documentos para servidores externos, criando risco de LGPD e custo recorrente sem preço público claro.
- Fonte: https://github.com/lyonzin/knowledge-rag — trecho conferido pelo código: "Everything runs in one Python process with embedded ChromaDB and FastEmbed ONNX models"

## Quem paga
- Quem paga: Escritórios de advocacia de médio porte em São Paulo que precisam localizar cláusulas e jurisprudência em milhares de PDFs de processos
- Por que pagaria (hipótese): Para evitar enviar documentos sensíveis a servidores externos (risco LGPD) e eliminar custo recorrente sem preço público claro
- Alternativa paga: MonoChat, base de conhecimento de IA que armazena dados em VectorDB escolhido pelo usuário
- Preço publicado: US$ 150 de crédito para o primeiro mês de Growth, sem cartão de crédito
- Fonte: https://monochat.ai/pt/features/ai-knowledge-base — trecho conferido pelo código: "O seu primeiro mês de Growth é por nossa conta: US$ 150 de crédito MonoChat, sem cartão de crédito."

## Vantagem
- Alternativa simples: Hoje o escritório busca cláusulas e jurisprudência manualmente em pastas de PDFs com Ctrl+F ou por meio de SaaS de base de conhecimento que enviam documentos para servidores externos.
- Vantagem concreta: Busca híbrida BM25 + vetorial com reranking cross-encoder roda em um único processo Python com ChromaDB e FastEmbed embutidos, sem Docker, banco externo nem API paga, mantendo os PDFs no próprio servidor do escritório para reduzir risco de LGPD e custo recorrente.
- Maior risco: O modelo de embedding padrão informado é o BAAI/bge-small-en-v1.5, otimizado para inglês, então a qualidade da busca semântica em português jurídico ainda precisa ser validada antes da adoção.

## Viabilidade
- Peça técnica: lyonzin/knowledge-rag (https://github.com/lyonzin/knowledge-rag)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-29, 320 estrelas
- Execução: local
- Requisitos: Python 3.11+ e Node.js 16+; modelos FastEmbed de cerca de 150 MB baixados na primeira execução; sem Docker, servidor de banco ou chave de API
- Menor versão para uma pessoa: Servidor MCP em um processo Python que indexa documentos e código com ChromaDB e FastEmbed embutidos e expõe 13 ferramentas de busca híbrida BM25 mais vetor com reranking cross-encoder
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 100 documentos jurídicos públicos (jurisprudência STJ/STF) mais 50 perguntas com resposta conhecida, indexados localmente em um processo Python
- Saída esperada: lista top-5 de documentos retornados pela busca híbrida BM25+vetor com reranking para cada pergunta
- Métrica: Recall@5 (percentual de perguntas cujo documento correto aparece nos 5 primeiros resultados)
- Meta de sucesso: Recall@5 >= 80% com reranking ativado
- Limite de reprovação: Recall@5 < 60% com reranking ativado

## Decisão
Decisão: APTO

- Motivo: O protótipo é de baixo custo e testável localmente; o único risco bloqueante é a qualidade do embedding em português jurídico, que a própria análise já prevê validar com Recall@5 >= 80% antes de adotar.
- Próximo passo verificável: Baixar 100 jurisprudências públicas do STJ/STF em PDF, indexá-las localmente com o servidor MCP e rodar as 50 perguntas de teste, medindo Recall@5 com e sem reranking; concluir se Recall@5 >= 80% com reranking ativado.

Feito: rodada 020 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Baixar 100 jurisprudências públicas do STJ/STF em PDF, indexá-las localmente com o servidor MCP e rodar as 50 perguntas de teste, medindo Recall@5 com e sem reranking; concluir se Recall@5 >= 80% com reranking ativado.

## Páginas abertas nesta rodada
- https://github.com/shinpr/mcp-local-rag (GitHub, 2026-12-25)
- https://github.com/veyliss/ai-localbase (GitHub, 2026-11-29)
- https://github.com/software-mansion-labs/react-native-rag (GitHub, 2026-11-19)
- https://github.com/lyonzin/knowledge-rag (GitHub, 2026-12-29)
- https://fineguide.ai/pt/knowledge-base (Página web, sem data)
- https://monochat.ai/pt/features/ai-knowledge-base (Página web, sem data)
- https://bodity.vercel.app/blog/como-treinar-chatbot-com-documentos (Página web, sem data)
