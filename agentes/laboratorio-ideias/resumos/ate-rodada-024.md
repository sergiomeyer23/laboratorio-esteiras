# Resumo do Laboratório de Ideias

Rodadas cobertas: até 024
Atualizado em: 2026-12-30 18:23:58 (Brasília)

## Última rodada (024): chatbot de atendimento com base de conhecimento local

Proposta: Chatbot de atendimento para clínicas veterinárias brasileiras, respondendo dúvidas frequentes (vacinas, horários, preços) a partir de uma base de conhecimento local, sem mensalidade de SaaS.

### Problema
- Problema: Clínicas veterinárias pequenas recebem dezenas de mensagens repetidas por dia no WhatsApp sobre vacinas, preços e horários, e pagam R$ 297 a R$ 1.399 por mês por chatbots SaaS com implantação cara, algo inviável para uma pessoa sozinha e com pouco capital.
- Fonte: https://github.com/vicharanashala/cp1 — trecho conferido pelo código: "Curio — a knowledge base that improves itself. Curated FAQ + grounded AI chatbot, a quality-gated Q&A forum, and reputation-based governance."

### Quem paga
- Quem paga: Clínicas veterinárias brasileiras pequenas que recebem dezenas de mensagens repetidas por dia no WhatsApp
- Por que pagaria (hipótese): Para automatizar respostas frequentes sobre vacinas, horários e preços sem depender de mensalidade SaaS cara
- Alternativa paga: ChatBanana, chatbot com IA para atendimento via WhatsApp
- Preço publicado: R$ 297 a R$ 897 por mês
- Fonte: https://chatbanana.com.br/precos — trecho conferido pelo código: "A assinatura do ChatBanana custa de R$ 297 a R$ 897 por mês"

### Vantagem
- Alternativa simples: Responder manualmente no WhatsApp copiando textos de uma lista de perguntas frequentes, ou contratar chatbot SaaS com mensalidade e implantação cara.
- Vantagem concreta: Base local com FAQ curada e busca híbrida keyword + semântica, rodando em mock mode offline sem chamadas de IA ao vivo, eliminando mensalidade de SaaS.
- Maior risco: Exige instalar Node.js e MongoDB localmente e, para busca semântica real, configurar chaves de API rotacionadas; adoção pode ser limitada por falta de suporte técnico na clínica.

### Viabilidade
- Peça técnica: vicharanashala/cp1 (https://github.com/vicharanashala/cp1)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-06-04, 13 estrelas
- Execução: misto
- Requisitos: Node.js >= 20 e MongoDB local ou via Docker Compose; chaves de API opcionais para embeddings/IA, com rotação round-robin.
- Menor versão para uma pessoa: A menor versão usa FAQ curada, busca híbrida por palavra-chave e semântica, chatbot RAG e modo mock offline, sobre Node.js e MongoDB local.
- Prazo (estimativa): 4 semana(s)

### Experimento
- Entrada: 30 perguntas sintéticas típicas de clínica veterinária (vacinas, horários, preços), cada uma com resposta esperada extraída da FAQ curada
- Saída esperada: resposta textual do chatbot contendo a informação correta da FAQ ou indicação de não saber
- Métrica: acurácia de resposta, percentual de perguntas respondidas corretamente sem API paga em modo mock offline
- Meta de sucesso: acurácia >= 85%
- Limite de reprovação: acurácia < 70%

### Decisão
Decisão: CONSERTAR

- Motivo: A análise não informa a licença do código e depende de instalação local, o que afeta viabilidade e conformidade.
- Próximo passo verificável: Verificar a licença do repositório e executar as 30 perguntas em modo mock offline para medir a acurácia.

## Ranking

Licença conferida na API do GitHub antes da análise. Ideia sem licença declarada fica fora do ranking.

| Posição | Ideia | Nota | Licença | Quem paga | Semanas | Maior risco | Rodada |
|---|---|---|---|---|---|---|---|
| 1 | aakashnath/InvoiceGuard-AI | 9 | MIT | Empresa (PME/Contábil) | 2 | Alto custo de softwares proprietários | 012 |
| 2 | talonicdev/talonic-python | 9 | MIT | Empresa (PME/Contábil) | 2 | Dependência de API keys de concorrentes | 012 |
| 3 | zackees/transcribe-anything | 9 | MIT | Advogados brasileiros que transcrevem audiências e depoimentos para petições | 3 | Em computador comum sem GPU a transcrição pode ser lenta, e a instalação exige backends isolados com dependências próprias. | 021 |
| 4 | vinta/hal-9000 | 8 | MIT | Escritórios de contabilidade e advocacia (consultoria de documentos) | não apurado | alucinações de contexto em consultas jurídicas sem ajuste fino | 002 |
| 5 | ainova-systems/operator-autopilot | 8 | MIT | Empreendedores e gestoras de PMEs (automação de tarefas) | não apurado | falhas silenciosas em automação crítica sem feedback humano | 002 |
| 6 | RavioleLabs/invoice-fixtures | 8 | MIT | Desenvolvedores/startups de IA | 2 | Dados sintéticos podem não replicar 100% a complexidade do padrão fiscal brasileiro (códigos de barra, Sefaz). | 004 |
| 7 | tinyasr | 8 | GPL-3.0 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4 | 005 |
| 8 | nampara-ai/librarian | 8 | MIT | PMEs varejistas e escritórios contábeis que acumulam PDFs | 6 semanas | Dependência de qualidade do texto de entrada | 007 |
| 9 | unified-kg-rag-on-aws | 8 | Apache-2.0 | empresa (escritório de advocacia/contabilidade) | 2 | necessidade de atualização manual do índice | 009 |
| 10 | dreamshiftdev/dreamshift | 8 | MIT | Escritórios de contabilidade e PMEs (adoção comunitária) | incerta | mercado saturado de automação | 010 |
| 11 | Macenajp/Security-Log-Analyzer | 8 | MIT | PMEs e escritórios de contabilidade (serviço de segurança e auditoria) | 6 | Necessidade de conhecimento técnico para configuração de logs em ambientes brasileiros diversificados | 011 |
| 12 | analyticTalesmith/invoice-ocr-llm-finetune | 8 | MIT | Desenvolvedor (Indie/Estúdio) | 4 | Complexidade de finetuning e falta de pesos | 012 |
| 13 | lektohq/lekto | 8 | GPL-3.0 | empresas de médio/grande porte que exigem compliance e auto-hospedagem | 4 | curva de implantação exige conhecimento técnico interno | 015 |
| 14 | metadist/synaplan | 8 | Apache-2.0 | PME que quer canal próprio no WhatsApp sem taxa mensal | 5 | Orquestração de contexto consistente across WhatsApp e e-mail usando modelos locais; risco de vazamento de dados sensíveis | 017 |
| 15 | habanada/BadgerPilot | 8 | MIT | empresa/ferramenta de dev | 8 | configuração complexa de pipelines | 018 |
| 16 | clanker-mind | 8 | MIT | PMEs que buscam automações simples sem custos de API | 0 | risco médio de hardware insuficiente para ajustes finos extensivos | 019 |
| 17 | Yu-ChangCheng/manufacturing-forecasting-framework | 8 | MIT | Pequenas fábricas de embalagens descartáveis no Brasil, por meio do comprador ou gestor de estoque que decide pedidos semanais. | 4 | A maior risco é de adoção e dados: a fábrica pode não ter histórico limpo em planilha e o modelo pode não superar a regra do ano passado em séries curtas ou muito irregulares. | 022 |
| 18 | huridocs/pdf-document-layout-analysis | 8 | Apache-2.0 | Prefeituras brasileiras que precisam cumprir exigência legal de classificação arquivística de documentos digitalizados | 4 | A maior risco é a precisão em documentos digitalizados de baixa qualidade e a adoção por servidores sem suporte técnico para operar Docker localmente. | 023 |
| 19 | vicharanashala/cp1 | 8 | MIT | Clínicas veterinárias brasileiras pequenas que recebem dezenas de mensagens repetidas por dia no WhatsApp | 4 | Exige instalar Node.js e MongoDB localmente e, para busca semântica real, configurar chaves de API rotacionadas; adoção pode ser limitada por falta de suporte técnico na clínica. | 024 |
| 20 | openamer/openamer | 7 | Apache-2.0 | Pequenos varejos (análise de vendas/estoque) | não apurado | performance de queries vetoriais em hardware de entrada sob carga | 002 |
