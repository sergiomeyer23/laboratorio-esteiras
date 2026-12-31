# Resumo do Laboratório de Ideias

Rodadas cobertas: até 025
Atualizado em: 2026-12-30 21:27:49 (Brasília)

## Última rodada (025): RAG local barato para pequenos negócios

Proposta: Chatbot local de RAG para contadores autônomos consultarem PDFs de normas tributárias sem API paga

### Problema
- Problema: Contadores autônomos brasileiros gastam horas buscando informações em PDFs de legislação e manuais da Receita Federal, sem orçamento para sistemas de IA pagos
- Fonte: https://github.com/weiwill88/Local_Pdf_Chat_RAG — trecho conferido pelo código: "A transparent, runnable Python implementation for learning and inspecting RAG"

### Quem paga
- Quem paga: contadores autônomos brasileiros que consultam PDFs de legislação e manuais da Receita Federal
- Por que pagaria (hipótese): eles gastam horas buscando informações em PDFs de legislação e manuais da Receita Federal, sem orçamento para sistemas de IA pagos
- Alternativa paga: serviços de chat com documentos de IA como o 1min.ai
- Preço publicado: não apurado (nenhum preço publicado nas fontes abertas)
- Fonte: https://1min.ai/pt-BR/ai-document-chat — trecho conferido pelo código: "Envie PDFs ou documentos e converse com a IA para resumir, responder perguntas, extrair insights"

### Vantagem
- Alternativa simples: Hoje o contador autônomo faz busca manual com Ctrl+F e leitura sequencial em PDFs de normas e manuais da Receita Federal, ou recorre a serviços pagos de chat com documentos como o 1min.ai.
- Vantagem concreta: Permite perguntar em linguagem natural sobre os PDFs tributários e obter respostas com trechos recuperados pelo pipeline híbrido FAISS+BM25 com reranking, rodando localmente com Ollama sem depender de API paga.
- Maior risco: O repositório é educacional e não production-ready, exigindo autenticação, persistência, avaliação e controles de segurança antes de uso com dados reais, além do risco de resposta incorreta em temas fiscais sensíveis.

### Viabilidade
- Peça técnica: weiwill88/Local_Pdf_Chat_RAG (https://github.com/weiwill88/Local_Pdf_Chat_RAG)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-30, 964 estrelas
- Execução: misto
- Requisitos: Python, FAISS, BM25, reranking, Gradio UI, FastAPI; backend local via Ollama ou APIs externas SiliconFlow/OpenAI
- Menor versão para uma pessoa: menor versão usa Ollama local para gerar respostas sobre PDFs indexados com FAISS e BM25, exibidos numa interface Gradio
- Prazo (estimativa): 3 semana(s)

### Experimento
- Entrada: 5 PDFs públicos da Receita Federal (Instruções Normativas e manuais tributários) + 20 perguntas sintéticas com gabarito extraído dos próprios PDFs
- Saída esperada: resposta em linguagem natural com trechos recuperados pelo pipeline FAISS+BM25+reranking e citação do trecho fonte
- Métrica: acerto da resposta (match com gabarito) e tempo de resposta por pergunta
- Meta de sucesso: acerto >= 80% das 20 perguntas e tempo <= 30 s por pergunta
- Limite de reprovação: acerto < 60% ou tempo > 120 s por pergunta reprova a proposta

### Decisão
Decisão: CONSERTAR

- Motivo: A proposta promete RAG sem API paga, mas a execucao e 'misto' com SiliconFlow/OpenAI, criando inconsistencia; alem disso, respostas incorretas em temas fiscais tem alto risco.
- Próximo passo verificável: Fixar escopo 100% local com Ollama, remover dependencias de APIs externas do plano e rodar experimento piloto com 5 PDFs da Receita Federal e 20 perguntas com gabarito, medindo acerto e tempo.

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
