# Rodada 009 · Viabilidade

Tema: RAG local barato para pequenos negócios
Gerado em: 2026-12-28 14:03:30 (Brasília)

## Conferi o colega

**unified-kg-rag-on-aws**
A análise indica boa viabilidade técnica para o público-alvo descrito. O framework unificado permite testar diferentes estratégias de grafo sobre um mesmo índice, o que reduz o tempo de ajuste. O ponto fraco destacado é a dependência de conhecimento prévio sobre estruturas de grafo para aproveitar o "hybrid retrieval". Não há custo de API, o que atende a microempresas com LGPD rígida, desde que haja alguém capaz de manter o índice atualizado. O risco de sobrecarga de memória em indexes muito grandes não foi detalhado nas fontes, mas é uma hipótese técnica plausível para ambientes com servidores modestos.

**sentinel-rag**
A proposta de multi-tenant com "zero confiança" via OpenFGA e Postgres RLS é o diferencial mais forte encontrado. A arquitetura resolve o problema de isolamento de dados entre filiais sem exigir migração para nuvem. O risco técnico apontado é a complexidade de sincronização de políticas de acesso (ReBAC) em tempo real quanto o número de tenants cresce. A licença MIT e a ausência de taxa de assinatura tornam o custo operacional zero se a equipe tiver familiaridade com PostgreSQL e controle de acesso, o que é um "se" significativo para o público brasileiro de pequenas empresas.

**simple-local-rag**
A simplicidade é o maior atrativo, mas também o maior limite. A fonte descreve um pipeline "from scratch", o que significa que a implementação levará tempo de desenvolvimento inicial significativo antes de ficar pronto para o cliente. O risco técnico é a manutenção de compatibilidade entre versões de LLM e a biblioteca de embeddings escolhida; projetos open-source desse tipo costumam quebrar a cada atualização menor de dependências. Para o público de comércios varejistas, a falta de interface administrativa amigável pode exigir capacitação do usuário final, o que adiciona custo oculto não explicitado nas fontes.

Feito: não detalhado pelo modelo
Pendente: não detalhado pelo modelo
Próxima tarefa: não detalhado pelo modelo


## Páginas abertas nesta rodada
- https://github.com/awslabs/unified-kg-rag-on-aws (GitHub, 2026-12-28)
- https://github.com/actionazero/glm-desktop (GitHub, 2026-12-28)
- https://github.com/Bahabie/sentinel-rag (GitHub, 2026-12-28)
- https://github.com/anish3565/Product_Research_AI_Agent (GitHub, 2026-12-28)
- https://github.com/ZiadLeydham/student-performance-prediction (GitHub, 2026-12-28)
- https://github.com/H12m60/CampusMind-AI (GitHub, 2026-12-28)
- https://github.com/redd34/Semdis (GitHub, 2026-12-28)
- https://github.com/jonfairbanks/local-rag (Página web, sem data)
- https://github.com/mrdbourke/simple-local-rag (Página web, sem data)
