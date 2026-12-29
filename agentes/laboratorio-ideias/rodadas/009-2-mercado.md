# Rodada 009 · Mercado

Tema: RAG local barato para pequenos negócios
Gerado em: 2026-12-28 14:03:30 (Brasília)

## Conferi o colega

**unified-kg-rag-on-aws**
*   **Quem pagaria:** Escritórios pequenos de advocacia ou contabilidade que já possuem servidores locais e precisam de funcionalidade avançada de grafo sem custos de nuvem.
*   **Dor:** Manter dados sensíveis (processos, NFs) dentro da empresa, atendendo LGPD, sem pagar por serviços de IA generativa na nuvem.
*   **Concorrentes:** Não há preço informado nas fontes, mas concorrentes diretos no mercado de RAG open-source incluem o *llama-index* e o *LangChain*, que são gratuitos para uso local.
*   **Regra brasileira:** LGPD é o principal obstáculo; a solução atende ao requisito de não transferir dados pessoais para fora do ambiente controlado.
*   **Solução boa e barata:** Sim. O framework é open-source (Apache-2.0) e roda em hardware comum, eliminando custos de API.

**sentinel-rag**
*   **Quem pagaria:** Empresas com múltiplas filiais ou parceiros que precisam compartilhar conhecimento mantendo dados sensíveis isolados e criptografados.
*   **Dor:** Compartilhar bases de conhecimento sem correr o risco de vazar contratos ou dados de clientes (NFs) em um ambiente multi-tenant.
*   **Concorrentes:** O *Open-source RAG* geral (como *LlamaIndex*) não tem o controle de acesso "zero confiança" integrado via Postgres e OpenFGA mencionado no projeto. Não há preço de licença na fonte.
*   **Regra brasileira:** LGPD e a necessidade de Nota Fiscal eletrônica exigem criptografia e isolamento de dados, que a plataforma proposta oferece via vault local de PII.
*   **Solução boa e barata:** Sim. Licença MIT e arquitetura local permitem implantação gratuita em servidores próprios, sem assinaturas.

**simple-local-rag**
*   **Quem pagaria:** Comércios varejistas, prestadores de serviço e microempresas que desejam um assistente para manuais ou históricos own-compras.
*   **Dor:** Criar um assistente inteligente para consultar documentos internos sem gastar dinheiro em APIs de IA e sem risco de vazar dados de clientes.
*   **Concorrentes:** Outras pipelines RAG open-source como o *rag-nvidia* ou *text-generation-webui*. Não há preço de produto específico nas fontes.
*   **Regra brasileira:** LGPD é o foco; a dor do usuário é justamente evitar que dados de clientes vazeem para treinamento de modelos externos.
*   **Solução boa e barata:** Sim. O repositório é gratuito e desenhado para rodar "do zero" na máquina do usuário, sem custos recorrentes.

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
