# Garimpo · rodada 023

Tema do refoco: RAG local barato
Gerado em: 2026-12-30 18:26:04 (Brasília)

Descoberta: Servidor RAG local que indexa PDF, DOCX, Markdown e texto com busca semantica e por palavras-chave, sem API paga; serve para estudar RAG privado e offline em maquina unica.

## Problema
- Problema: Escritorios de advocacia no Brasil acumulam contratos e processos em PDF e precisam localizar clausulas sem enviar dados a APIs externas, evitando custo e risco de LGPD.
- Fonte: https://github.com/shinpr/mcp-local-rag — trecho conferido pelo código: "No API key, Docker, Python, or external database is required."

## Quem paga
- Quem paga: Escritórios de advocacia brasileiros que precisam localizar cláusulas em PDFs sem enviar dados para APIs externas, por risco de LGPD
- Por que pagaria (hipótese): Evitam custo recorrente de SaaS por documento e mantêm segredo profissional, já que o índice roda offline na máquina do escritório
- Alternativa paga: MonoChat, plataforma SaaS de base de conhecimento com IA que processa PDFs e gera embeddings em VectorDB
- Preço publicado: US$ 150 de crédito para o primeiro mês de Growth
- Fonte: https://monochat.ai/pt/features/ai-knowledge-base — trecho conferido pelo código: "O seu primeiro mês de Growth é por nossa conta: US$ 150 de crédito MonoChat, sem cartão de crédito."

## Vantagem
- Alternativa simples: Hoje a busca costuma ser manual em PDFs com Ctrl+F ou leitura dos contratos, limitada a termos exatos e sem retorno de trecho com página.
- Vantagem concreta: O repositório combina busca semântica com palavras-chave e retorna trechos com página ou linha, mantendo os documentos no computador sem API paga; frente ao MonoChat, evita envio a SaaS e custo recorrente.
- Maior risco: Exige Node.js 22.20+, download inicial do modelo com internet e indexação local; os resultados ainda dependem da qualidade do texto extraído do PDF e podem exigir validação humana.

## Viabilidade
- Peça técnica: shinpr/mcp-local-rag (https://github.com/shinpr/mcp-local-rag)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-25, 454 estrelas
- Execução: local
- Requisitos: Node.js 22.20 ou posterior; internet no primeiro uso para baixar o pacote npm e o modelo de embedding; diretório de documentos definido em BASE_DIR; caminhos absolutos para DB_PATH e CACHE_DIR recomendados.
- Menor versão para uma pessoa: A menor versão indexa PDF, DOCX, Markdown e texto em uma máquina única e permite busca semântica e por palavras-chave via MCP ou CLI, usando modelo de embedding local em ONNX sem chave de API.
- Prazo (estimativa): 1 semana(s)

## Experimento
- Entrada: 50 documentos públicos (contratos e decisões judiciais em PDF/DOCX/MD) com 20 perguntas sobre cláusulas específicas, todas com resposta conhecida no corpus
- Saída esperada: trechos retornados com página ou linha de origem para cada pergunta
- Métrica: recall@5 — fração das perguntas cuja cláusula-alvo aparece nos 5 primeiros resultados
- Meta de sucesso: recall@5 >= 80%
- Limite de reprovação: recall@5 < 60%

## Decisão
Decisão: APTO

- Motivo: A proposta atende a um nicho concreto de escritórios de advocacia, mantém indexação e busca offline sem API paga e possui experimento com métrica e meta definidas.
- Próximo passo verificável: Montar o corpus de 50 documentos públicos e as 20 perguntas com respostas conhecidas, executar as buscas e calcular o recall@5 para verificar se atinge ao menos 80%.

Feito: rodada 023 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Montar o corpus de 50 documentos públicos e as 20 perguntas com respostas conhecidas, executar as buscas e calcular o recall@5 para verificar se atinge ao menos 80%.

## Páginas abertas nesta rodada
- https://github.com/shinpr/mcp-local-rag (GitHub, 2026-12-25)
- https://github.com/veyliss/ai-localbase (GitHub, 2026-11-29)
- https://github.com/software-mansion-labs/react-native-rag (GitHub, 2026-11-19)
- https://github.com/amscotti/local-LLM-with-RAG (GitHub, 2026-07-11)
- https://fineguide.ai/pt/knowledge-base (Página web, sem data)
- https://monochat.ai/pt/features/ai-knowledge-base (Página web, sem data)
- https://www.jotform.com/pt/ai/agents/chatbot-base-de-conhecimento (Página web, sem data)
