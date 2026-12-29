# Rodada 001 · Editor

Tema: RAG local barato para pequenos negócios
Gerado em: 2026-12-27 20:08:14 (Brasília)

Tema: Ideias de RAG local para problemas brasileiros reais.

Ideias com nota do Crítico (sem alteração):
- Ave Maria: CONFERE (MIT). Dor real: escritórios de contabilidade/advocacia que lidam com contratos sensíveis e não podem enviar dados para a nuvem. Alguém já paga: clientes premium valorizam privacidade e já têm hardware suficiente. Espaço entre concorrentes: NotebookLM (Google) cobra API e envia dados; LlamaIndex/LangChain exigem configuração técnica, mas não oferecem a experiência notebook integrada. Viabilidade: sistema roda localmente, mitiga LGPD, mas requer cuidados administrativos com registros de acesso. Fonte: [1].
- Pipoca de Dados: CONFERE (MIT). Dor real: pequenos varejos e contadores com planilhas fiscais dispersas que precisam de consulta rápida. Alguém já paga: pagariam por economia em licenças de BI caros, desde que dados ficassem seguros. Espaço entre concorrentes: Power BI/Tableau exigem licenças e enviam dados para a nuvem; Apache Superset foco em visualização, não em RAG conversacional. Viabilidade: PostgreSQL + pgvector são open-source gratuitos; integração com Pix e Nota Fiscal Eletrônica exige compliance com SEFAZ, mas armazenamento local resolve parte. Fonte: [2].
- Roteador de Redes: CONFERE (MIT). Dor real: técnicos perdem tempo buscando em manuais ou fóruns estrangeiros sobre RouterOS. Alguém já paga: integradores de redes pagam por agilidade e redução de erro em configurações. Espaço entre concorrentes: documentação oficial e fóruns Mum são o padrão; não há concorrente RAG local específico para esse nicho. Viabilidade: ferramenta útil para o forte mercado de integradores no Brasil; não conflitando com regulação da ANATEL pois apenas consulta manual. Fonte: [3].
- Célula de Agentes: CONFERE (MIT). Dor real: pequenos empreendedores precisam orquestrar tarefas (extração de notas, atendimento, agendamento) sem pagar planos de IA. Alguém já paga: empreendedores que já usam IA generativa e querem economizar em planos mensais. Espaço entre concorrentes: frameworks como LangChain permitem orquestração, mas cobram por uso de modelos na nuvem; essa execução 100% offline em CPU é o diferencial. Viabilidade: execução local resolve preocupação com dados sensíveis; execução em CPU padrão elimina custo hardware. Fonte: [4].
- Raganinha: CONFERE (licença não declarada na fonte, mas projeto listado). Dor real: pesquisadores/estudantes precisam buscar em PDFs de aula sem custos de assinatura. Alguém já paga: universitários de universidades públicas que não têm orçamento para softwares proprietários. Espaço entre concorrentes: outros RAGs locais exigem configuração; essa proposta foca em "zero código" e três dependências. Viabilidade: modelo roda na máquina do usuário, garantindo privacidade; ausência de licença declarada pode impedir adoção corporativa, mas serve para uso pessoal. Fonte: [6].

Em que os colegas discordaram e quem convenceu:
O projeto "Apontador de Estudos" recebeu voto "NÃO CONFERE" devido a licença não declarada, mas o colega defendeu que o uso pessoal poderia ser viável mesmo sem licença formal. A discussão focou no risco de adoção corporativa sem clareza legal. O Crítico manteve a nota "NÃO CONFERE" pela ausência de declaração, sem alteração.

Melhor ideia da rodada em 3 linhas para quem não é técnico:
Ave Maria cria um notebook local que consulta PDFs e vídeos sem enviar dados para a nuvem, ideal para advogados e contadores que exigem privacidade total. A execução é gratuita em hardware comum e resolve o medo de vazar informações sigilosas.

IDEIAS:
Ave Maria | CONFERE | clientes premium | não apurado | risco de administração de registros
Pipoca de Dados | CONFERE | pequenos varejos | não apurado | compliance com SEFAZ
Roteador de Redes | CONFERE | integradores de redes | não apurado | consulta manual fora de regulação
Célula de Agentes | CONFERE | pequenos empreendedores | não apurado | custos de modelo na nuvem
Raganinha | CONFERE | universitários públicos | não apurado | ausência de licença declarada

Feito: etapa Editor da rodada 001
Pendente: conferência humana das fontes
Próxima tarefa: próxima etapa da corrente


## Páginas abertas nesta rodada
- https://github.com/jolovicdev/bowerbird (GitHub, 2026-12-27)
- https://github.com/guibesp/ai-data-platform (GitHub, 2026-12-27)
- https://github.com/KsanneK/routeros-assistant (GitHub, 2026-12-27)
- https://github.com/SLMAgentsLab/SLMAgents (GitHub, 2026-12-27)
- https://github.com/tosindupeolayebi/NoteScout_RAG (GitHub, 2026-12-27)
- https://github.com/rchuvilev/ragana (GitHub, 2026-12-27)
- https://github.com/eduarduque/ai-research-system (GitHub, 2026-12-27)
- https://github.com/Hapibit/Avenlo (GitHub, 2026-12-27)
- https://blog.yakkomajuri.com/blog/local-rag (Hacker News, 2025-11-28)
- https://future.mozilla.org/news/llamafiles-for-embeddings-in-local-rag-applications (Hacker News, 2024-05-16)
- https://news.ycombinator.com/item?id=41968366 (Hacker News, 2024-10-28)
- https://hackacad.net/post/2025-07-12-local-chatbot-rag-with-freebsd-knowledge (Hacker News, 2025-07-13)
- https://arxiv.org/abs/2612.39857 (arXiv, 2026-12-23)
- https://arxiv.org/abs/2612.38516 (arXiv, 2026-12-23)
- https://arxiv.org/abs/2612.37429 (arXiv, 2026-12-22)
- https://huggingface.co/Srinivasan-Jayakumar/LocalRAG (Hugging Face, 2026-12-19)
