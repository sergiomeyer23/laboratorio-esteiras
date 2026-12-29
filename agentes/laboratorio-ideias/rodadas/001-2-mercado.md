# Rodada 001 · Mercado

Tema: RAG local barato para pequenos negócios
Gerado em: 2026-12-27 20:08:14 (Brasília)

## Conferi o colega

Os oito projetos listados oferecem um leque forte de ferramentas RAG local-first, todas voltadas ao "zero custo em API" e execução offline. Abaixo, a análise estruturada por achado, observando o público brasileiro, as dores, concorrência, regulação e a viabilidade de solução boa e barata.

### 1. Ave Maria (bowerbird)
*   **Quem pagaria:** Escritórios de contabilidade, escritórios de advocacia e pequenos bufês que lidam com manuais e contratos. O tipo de cliente valoriza privacidade e já tem hardware suficiente.
*   **Dor em uma frase:** Precisa consultar documentos internos sem enviar dados sigilosos para serviços de IA na nuvem.
*   **Concorrentes reais:** O próprio NotebookLM (Google) é o principal concorrente direto, mas cobra pelo uso de APIs e envia dados externos. Soluções open-source como **LlamaIndex** ou **LangChain** com embeddings locais são alternativas, mas exigem mais configuração técnica.
*   **Regra brasileira que pesa:** LGPD é o ponto central. Como o sistema roda localmente e não envia dados para a nuvem, o risco de vazamento é mitigado, mas a obrigatoriedade de manter notas fiscais e registros de acesso em ambiente seguro ainda exige cuidados administrativos.
*   **Solução boa e barata:** **Sim.** É a proposta principal do projeto: custo zero após a instalação em hardware existente.

### 2. Pipoca de Dados (ai-data-platform)
*   **Quem pagaria:** Pequenos varejos, contadores e gestores de pequenas empresas que acumulam planilhas fiscais e precisam de consulta rápida.
*   **Dor em uma frase:** Transformar arquivos dispersos (planilhas, PDFs) em uma base de dados pesquisável sem pagar por softwares corporativos caros.
*   **Concorrentes reais:** Ferramentas de BI como **Power BI** ou **Tableau** têm funcionalidades de IA, mas exigem licenças e enviam dados para a nuvem. O **Apache Superset** é uma alternativa open-source, mas mais focada em visualização que em RAG conversacional.
*   **Regra brasileira que pesa:** Integração com o **Pix** e emissão de **Nota Fiscal Eletrônica**. O sistema poderia indexar esses dados, mas qualquer consulta que envolva emissão de CF-e ou movimentação financeira deve atender às regras da SEFAZ, exigindo segurança no armazenamento local.
*   **Solução boa e barata:** **Sim.** Usa PostgreSQL + pgvector, que são tecnologias open-source e gratuitas, rodando em hardware próprio do cliente.

### 3. Roteador de Redes (routeros-assistant)
*   **Quem pagaria:** Integradores de redes, técnicos de TI e empresas que utilizam equipamentos MikroTik no Brasil.
*   **Dor em uma frase:** Dúvidas técnicas sobre configurações RouterOS que exigem busca em manuais técnicos ou fóruns estrangeiros, consumindo tempo.
*   **Concorrentes reais:** Documentação oficial do MikroTik e fóruns como o **Mum** (MikroTik User Meeting). Não há concorrente que ofereça RAG local específico para esse nicho.
*   **Regra brasileira que pesa:** Regulação de telecomunicações pela **ANATEL**. Embora o assistente não controle o equipamento, ele auxilia na configuração para conformidade com normas de espectro e instalação, o que é relevante para empresas do setor.
*   **Solução boa e barata:** **Sim.** Projeto open-source licenciado MIT, gratuito para uso e modificação.

### 4. Célula de Agentes (SLMAgents)
*   **Quem pagaria:** Pequenos empreendedores, freelancers e startups que precisam automatizar tarefas repetitivas (extrair dados, responder clientes) sem assinaturas mensais de IA.
*   **Dor em uma frase:** Querer automatizar processos internos como extração de dados de notas fiscais ou agendamento sem gerar custos recorrentes com APIs de IA.
*   **Concorrentes reais:** **Zapier** ou **Make (antigo Integromat)** conectando a APIs da OpenAI/Mistral. Essas plataformas cobram pelo fluxo de trabalho e exigem envio de dados para a nuvem. O **n8n** é uma alternativa self-hosted, mas o foco do SLMAgents é a execução de agentes de IA pura.
*   **Regra brasileira que pesa:** LGPD e o uso de **Pix** para pagamentos automatizados. Se os agentes forem usados para processar dados de clientes ou processar pagamentos via Pix, é necessário garantir anonimização e segurança dos dados locais.
*   **Solução boa e barata:** **Sim.** O grande atrativo é a execução 100% offline com custo zero em API, usando hardware standard (CPU).

### 5. Apontador de Estudos (NoteScout_RAG)
*   **Quem pagaria:** Estudantes de universidades públicas, pesquisadores e docentes.
*   **Dor em uma frase:** Pesquisar rapidamente em PDFs de aula ou artigos científicos próprios sem assinar bases pagas de periódicos ou ferramentas de IA.
*   **Concorrentes reais:** **Obsidian** com plugins de RAG, ou o **NotebookLM** do Google. O Obsidian é gratuito/local, mas muitas vezes requer configuração; o NotebookLM é fácil mas envia dados para a nuvem.
*   **Regra brasileira que pesa:** Direito autoral e acesso a material didático. Embora o foco seja pesquisa própria, o uso de PDFs de cursos particulares exige atenção para não violar direitos autorais de autores, embora o projeto se limite a documentos do próprio usuário.
*   **Solução boa e barata:** **Sim.** Projeto leve, gratuito e roda na máquina do estudante.

### 6. Raganinha (ragana)
*   **Quem pagaría:** Advogados, contadores e profissionais que precisam indexar processos ou balanços corporativos para consulta rápida.
*   **Dor em uma frase:** Indexar rapidamente uma pasta de documentos (processos, balanços) e fazer perguntas recebendo trechos exatos com página e timestamp, sem escrever código.
*   **Concorrentes reais:** Softwares jurídicos cobram caro por índices de processos. O **SummarizeBot** ou similares operam na nuvem. O **GPT Legal** é um exemplo de nicho, mas pago.
*   **Regra brasileira que pesa:** LGPD rigorosa para dados de processos e balanços. A capacidade de buscar "verbatim" com números de página exige que o usuário tenha o direito de acessar aqueles documentos, e o armazenamento deve ser seguro para evitar vazamento de dados sensíveis de clientes.
*   **Solução boa e barata:** **Sim.** A proposta é "zero código cola" e offline, sendo uma ferramenta gratuita para quem tem os documentos.

### 7. Assistente de Pesquisa Caseiro (ai-research-system)
*   **Quem pagaria:** Microempreendedores individuais (MEIs) e profissionais liberais que precisam de um "assistente de mercado".
*   **Dor em uma frase:** Ter um consultor local que consulta manuais, relatórios e notícias sem que os dados da empresa vazem para serviços externos.
*   **Concorrentes reais:** **Perplexity AI** ou **Claude** (versões web). Ambos são serviços pagos ou com limites e operam na nuvem. O **LlamaIndex** novamente é a base técnica open-source, mas este projeto entrega um sistema pronto.
*   **Regra brasileira que pesa:** Acesso a **notícias locais** e dados de mercado. O respeito à LGPD ao processar dados de CNPJ ou clientes é essencial. O sistema híbrido BM25 + vetores ajuda a reduzir alucinações em queries sobre fatos brasileiros específicos.
*   **Solução boa e barata:** **Sim.** Roda de graça com embeddings locais, sendo uma opção viável para MEIs que não podem pagar assinaturas de IA.

### 8. Companheiro de Mesa (Avenlo)
*   **Quem pagaría:** Profissionais solitários, designers, escritores e criadores de conteúdo que trabalham sozinhos em casa ou escritórios pequenos.
*   **Dor em uma frase:** Ter um assistente que entende o contexto do trabalho arquivado na máquina, ajudando na criatividade e recuperação de projetos passados, tudo offline.
*   **Concorrentes reais:** **Notion AI** ou **Copilot da Microsoft**. Ambos exigem assinaturas e conexão com a nuvem. O **Emacs** org-mode com integrações é a alternativa local, mas tem curva de aprendizado mais acentuada.
*   **Regra brasileira que pesa:** Criatividade e propriedade intelectual. O assistente não deve gerar conteúdo que viole direitos autorais de terceiros, e o armazenamento local da "memória auditable" ajuda o profissional a rastrear a origem de suas ideias, o que é útil em disputas trabalhistas ou de autoria.
*   **Solução boa e barata:** **Sim.** É um projeto open-source gratuito, focado em ser um "companheiro" local.

---

**Feito:** Análise completa de todos os 8 achados do Caçador, identificando público, dor, concorrência, regulação e viabilidade de solução boa e barata para o contexto brasileiro.

**Pendente:** Testar a compatibilidade desses projetos com hardware comum no mercado brasileiro (notebooks usados, miniPCs) e documentar o passo-a-passo de instalação para o público-alvo descrito.

**Próxima tarefa:** Mapear a comunidade de usuários open-source no Brasil (fóruns, grupos de Telegram/Matrix) para validar o interesse e possíveis parcerias para disseminação dessas ferramentas.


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
