# Resumo do Laboratório de Ideias

Rodadas cobertas: até 032
Atualizado em: 2027-01-02 00:30:59 (Brasília)

## Última rodada (032): chatbot de atendimento com base de conhecimento local

Proposta: Chatbot de atendimento local para corretores de imóveis autônomos responderem dúvidas de clientes com base em contratos, tabelas e regulamentos salvos no computador.

### Problema
- Problema: Corretores autônomos brasileiros atendem muitas perguntas repetitivas por WhatsApp e perdem tempo procurando informações em PDFs e documentos locais.
- Fonte: https://github.com/kostadindev/knowledge-base-builder — trecho conferido pelo código: "No key? It still works — `build()` falls back to raw extraction so you always get a result"

### Quem paga
- Quem paga: corretores de imóveis autônomos brasileiros que atendem clientes por WhatsApp
- Por que pagaria (hipótese): recebem perguntas repetitivas sobre contratos e tabelas e perdem tempo procurando documentos locais, querendo respostas instantâneas
- Alternativa paga: TotalBot, chatbot de WhatsApp com NLU para atendimento automatizado
- Preço publicado: PREMIUM R$ 1.200 00 Mensal (800 conversas únicas, 15 atendentes)
- Fonte: https://totalbot.net/planos-e-precos — trecho conferido pelo código: "PREMIUM R$ 1.200 00 Mensal 800 conversas únicas com janela de 24h cada 15 Atendentes"

### Vantagem
- Alternativa simples: Hoje o corretor busca manualmente em PDFs, tabelas e regulamentos salvos no computador e responde as dúvidas pelo WhatsApp.
- Vantagem concreta: A ferramenta consolida esses arquivos locais em uma base Markdown estruturada para RAG e chatbot, com extração bruta disponível mesmo sem chave de API paga.
- Maior risco: A qualidade depende dos extratores e, se usar sumarização com LLM, de chaves de API externas; o projeto tem apenas 11 estrelas e pode exigir manutenção manual.

### Viabilidade
- Peça técnica: kostadindev/knowledge-base-builder (https://github.com/kostadindev/knowledge-base-builder)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-08-16, 11 estrelas
- Execução: misto
- Requisitos: Pacote Python instalado via pip; fontes mais pesadas exigem extras opcionais; sumarização com LLM requer GOOGLE_API_KEY, OPENAI_API_KEY ou ANTHROPIC_API_KEY, mas a extração bruta funciona sem chaves.
- Menor versão para uma pessoa: A menor versão instala o pacote core e gera uma base de conhecimento em Markdown a partir de PDFs, DOCX e planilhas locais, usando extração bruta quando não há chave de API de LLM.
- Prazo (estimativa): 2 semana(s)

### Experimento
- Entrada: 20 perguntas sintéticas sobre 5 documentos públicos locais (contratos, tabelas e regulamentos), com respostas de referência
- Saída esperada: resposta gerada pelo chatbot com trecho fonte citado
- Métrica: acurácia das respostas corretas nas 20 perguntas
- Meta de sucesso: acerto >= 80%
- Limite de reprovação: acerto < 60%

### Decisão
Decisão: SEGUIR

- Motivo: Nicho com dor clara (perguntas repetitivas por WhatsApp e busca manual em PDFs) e alternativa paga cara (TotalBot R$ 1.200/mês), com caminho local viável via extração bruta sem API paga
- Próximo passo verificável: Instalar o pacote core via pip, gerar base Markdown a partir de 5 documentos públicos locais e rodar as 20 perguntas sintéticas medindo acurácia; conclusão quando acerto >= 80% em 2 semanas

## Ranking

Licença conferida na API do GitHub antes da análise. Ideia sem licença declarada fica fora do ranking.

| Posição | Ideia | Nota | Licença | Quem paga | Semanas | Maior risco | Rodada |
|---|---|---|---|---|---|---|---|
| 1 | aakashnath/InvoiceGuard-AI | 9 | MIT | Empresa (PME/Contábil) | 2 | Alto custo de softwares proprietários | 012 |
| 2 | talonicdev/talonic-python | 9 | MIT | Empresa (PME/Contábil) | 2 | Dependência de API keys de concorrentes | 012 |
| 3 | zackees/transcribe-anything | 9 | MIT | Advogados brasileiros que transcrevem audiências e depoimentos para petições | 3 | Em computador comum sem GPU a transcrição pode ser lenta, e a instalação exige backends isolados com dependências próprias. | 021 |
| 4 | breezedeus/Pix2Text | 9 | MIT | professores de matemática e física de cursinhos preparatórios brasileiros (ENEM e vestibulares) que digitalizam provas e apostilas | 4 | A precisão pode cair em fórmulas manuscritas ou layouts complexos, e a instalação local exige conhecimento técnico; o serviço online oficial cobre apenas chinês simplificado e inglês. | 027 |
| 5 | kostadindev/knowledge-base-builder | 9 | MIT | corretores de imóveis autônomos brasileiros que atendem clientes por WhatsApp | 2 | A qualidade depende dos extratores e, se usar sumarização com LLM, de chaves de API externas; o projeto tem apenas 11 estrelas e pode exigir manutenção manual. | 032 |
| 6 | vinta/hal-9000 | 8 | MIT | Escritórios de contabilidade e advocacia (consultoria de documentos) | não apurado | alucinações de contexto em consultas jurídicas sem ajuste fino | 002 |
| 7 | ainova-systems/operator-autopilot | 8 | MIT | Empreendedores e gestoras de PMEs (automação de tarefas) | não apurado | falhas silenciosas em automação crítica sem feedback humano | 002 |
| 8 | RavioleLabs/invoice-fixtures | 8 | MIT | Desenvolvedores/startups de IA | 2 | Dados sintéticos podem não replicar 100% a complexidade do padrão fiscal brasileiro (códigos de barra, Sefaz). | 004 |
| 9 | tinyasr | 8 | GPL-3.0 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4 | 005 |
| 10 | nampara-ai/librarian | 8 | MIT | PMEs varejistas e escritórios contábeis que acumulam PDFs | 6 semanas | Dependência de qualidade do texto de entrada | 007 |
| 11 | unified-kg-rag-on-aws | 8 | Apache-2.0 | empresa (escritório de advocacia/contabilidade) | 2 | necessidade de atualização manual do índice | 009 |
| 12 | dreamshiftdev/dreamshift | 8 | MIT | Escritórios de contabilidade e PMEs (adoção comunitária) | incerta | mercado saturado de automação | 010 |
| 13 | Macenajp/Security-Log-Analyzer | 8 | MIT | PMEs e escritórios de contabilidade (serviço de segurança e auditoria) | 6 | Necessidade de conhecimento técnico para configuração de logs em ambientes brasileiros diversificados | 011 |
| 14 | analyticTalesmith/invoice-ocr-llm-finetune | 8 | MIT | Desenvolvedor (Indie/Estúdio) | 4 | Complexidade de finetuning e falta de pesos | 012 |
| 15 | lektohq/lekto | 8 | GPL-3.0 | empresas de médio/grande porte que exigem compliance e auto-hospedagem | 4 | curva de implantação exige conhecimento técnico interno | 015 |
| 16 | metadist/synaplan | 8 | Apache-2.0 | PME que quer canal próprio no WhatsApp sem taxa mensal | 5 | Orquestração de contexto consistente across WhatsApp e e-mail usando modelos locais; risco de vazamento de dados sensíveis | 017 |
| 17 | habanada/BadgerPilot | 8 | MIT | empresa/ferramenta de dev | 8 | configuração complexa de pipelines | 018 |
| 18 | clanker-mind | 8 | MIT | PMEs que buscam automações simples sem custos de API | 0 | risco médio de hardware insuficiente para ajustes finos extensivos | 019 |
| 19 | Yu-ChangCheng/manufacturing-forecasting-framework | 8 | MIT | Pequenas fábricas de embalagens descartáveis no Brasil, por meio do comprador ou gestor de estoque que decide pedidos semanais. | 4 | A maior risco é de adoção e dados: a fábrica pode não ter histórico limpo em planilha e o modelo pode não superar a regra do ano passado em séries curtas ou muito irregulares. | 022 |
| 20 | huridocs/pdf-document-layout-analysis | 8 | Apache-2.0 | Prefeituras brasileiras que precisam cumprir exigência legal de classificação arquivística de documentos digitalizados | 4 | A maior risco é a precisão em documentos digitalizados de baixa qualidade e a adoção por servidores sem suporte técnico para operar Docker localmente. | 023 |
