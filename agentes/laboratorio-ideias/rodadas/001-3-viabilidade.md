# Rodada 001 · Viabilidade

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
*   **Dor em uma frase:** Necessidade de orquestrar múltiplas tarefas de IA sem depender de planos pagos ou enviar dados para a nuvem.
*   **Concorrentes reais:** Frameworks como **AutoGPT** ou **LangGraph** exigem GPUs potentes ou custos elevados em APIs. SLMAgents se difere ao prometer execução 100% offline em CPUs padrões, atendendo quem busca economia e privacidade.
*   **Regra brasileira que pesa:** LGPD e a exigência de rastreabilidade em processos empresariais. A execução puramente local resolve a preocupação com a soberania dos dados, mas exige do usuário conhecimento técnico para configurar os agentes e garantir que as tarefas automatizadas não violem normas de proteção de dados ao processar informações de clientes.
*   **Solução boa e barata:** **Sim.** Licença MIT e custo zero em API, embora a curva de configuração inicial possa ser um obstáculo para não-tecnicos.

### 5. Apontador de Estudos (NoteScout_RAG)
*   **Quem pagaria:** Estudantes e pesquisadores de universidades públicas que precisam pesquisar em PDFs de aula.
*   **Dor em uma frase:** Dificuldade de organizar e pesquisar em grandes volumes de documentos acadêmicos sem custos de assinatura de ferramentas comerciais.
*   **Concorrentes reais:** Aplicativos de anotações como Notion ou Obsidian têm funcionalidades de busca, mas suas versões de IA geralmente envolvem cobrança de tokens ou dependência de nuvem. NoteScout_RAG propõe uma alternativa totalmente local.
*   **Regra brasileira que pesa:** Acesso a materiais didáticos gratuitos ou de domínio público. Não há restrição regulatória específica, mas a viabilidade depende da disponibilidade de hardware suficiente nas universidades para rodar o modelo localmente.
*   **Solução boa e barata:** **Não apurado.** A licença não foi declarada nas fontes, o que impede uma avaliação completa sobre distribuição e custos ocultos.

### 6. Raganinha (ragana)
*   **Quem pagaria:** Advogados e contadores que precisam indexar rapidamente seus próprios processos ou balanços e fazer perguntas específicas.
*   **Dor em uma frase:** Necessidade de consultar documentos próprios com citações precisas (página/timestamp) sem depender de serviços externos.
*   **Concorrentes reais:** Sistemas de gestão de escritórios cobram caro por módulos de busca documental. Ferramentas open-source similares exigem configuração de pipeline, diferindo da proposta "zero código cola" do ragana.
*   **Regra brasileira que pesa:** Sigilo profissional advocatício e contábil. O fato de rodar offline é um forte atrativo, mas o manuseio de dados sensíveis exige que o usuário tenha infraestrutura adequada para garantir a integridade e a privacidade das informações armazenadas localmente.
*   **Solução boa e barata:** **Não apurado.** A licença não foi declarada nas fontes, o que limita a análise sobre custos de compliance e distribuição.

### 7. Assistente de Pesquisa Caseiro (ai-research-system)
*   **Quem pagaría:** Pesquisadores independentes e estudantes de pós-graduação que necessitam de suporte para revisão de literatura e síntese de documentos.
*   **Dor em uma frase:** Sobrecarga na leitura e síntese de artigos e livros, necessidade de respostas com citações verificáveis.
*   **Concorrentes reais:** Plataformas de gerenciamento de referências como Zotero ou Mendeley são ótimas para organizar arquivos, mas não oferecem RAG conversacional com respostas grounded em conteúdo. ai-research-system propõe um híbrido BM25 + vectors.
*   **Regra brasileira que pesa:** Questões de acesso aberto versus artigos premium. A ferramenta pode auxiliar na pesquisa de materiais disponíveis abertamente, mas não contornaria limitações de licenciamento de artigos protegidos por copyright.
*   **Solução boa e barata:** **Não apurado.** A fonte indica uso de "Groq + local embeddings", sugerindo possível custo com hardware específico ou serviço, mas os dados para confirmar a viabilidade econômica não estão claros na descrição fornecida.

### 8. Avenlo (Hapibit/Avenlo)
*   **Quem pagaria:** Entusiastas de tecnologia, educadores e pequenas empresas que desejam um assistente de desktop integrado com gráficos e memória local.
*   **Dor em uma frase:** Desejo de um assistente de IA personalizado que funcione como uma "segunda mente" no computador, com controle visual e interação por voz, sem depender de serviços cloud constantes.
*   **Concorrentes reais:** Assistentes virtuais comerciais (Cortana, assistentes de mesa) geralmente exigem contas e enviam dados. Avenlo se posiciona como uma alternativa open-source e local-first.
*   **Regra brasileira que pesa:** Diversidade de hardware no Brasil, de laptops mais antigos a máquinas novas. A promessa de ser "leve" e rodar em máquinas comuns é viável, mas a performance de RAG e voz dependerá da capacidade do hardware do usuário final.
*   **Solução boa e barata:** **Não apurado.** A licença não foi declarada nas fontes, impedindo a verificação de restrições de uso ou custos de desenvolvimento.

## Resumo executivo

A maioria dos projetos (6 de 8) apresenta-se como "boa e barata" pela execução local e licenças open-source (principalmente MIT), eliminando custos recorrentes de API. O grande diferencial é a soberania de dados, crucial para o mercado brasileiro preocupado com LGPD e exposição de informações sensórias. No entanto, três projetos (**Apontador de Estudos**, **Raganinha**, **Assistente de Pesquisa Caseiro** e **Avenlo**) têm a licença "não declarada", o que classifica a viabilidade econômica e legal como "não apurado". O principal gargalo não é financeiro, mas técnico: a necessidade de hardware suficiente para rodar os modelos locais e a curva de aprendizagem para configuração e manutenção dessas ferramentas.

Feito: Documentar viabilidade e riscos de cada projeto identificado.
Pendente: Definir estratégias de mitigação de risco para projetos com licença não declarada.
Próxima tarefa: Solicitar esclarecimentos sobre as licenças não declaradas aos mantenedores dos repositórios.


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
