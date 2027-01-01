# Resumo do Laboratório de Ideias

Rodadas cobertas: até 028
Atualizado em: 2027-01-01 00:49:38 (Brasília)

## Última rodada (028): extração de dados de notas fiscais e boletos com IA aberta

Proposta: Ferramenta local de extração de dados de NF-e e boletos para oficinas mecânicas autônomas, sem API paga.

### Problema
- Problema: Oficinas mecânicas autônomas recebem dezenas de notas fiscais de peças e boletos de fornecedores por mês e digitam manualmente os dados no sistema de gestão financeira.
- Fonte: https://github.com/sifter-ai/sifter — trecho conferido pelo código: "Open-source document intelligence engine — schema-driven extraction, NL query, MCP server, Python and TypeScript SDKs. Self-hostable under MIT."

### Quem paga
- Quem paga: Oficinas mecânicas autônomas que recebem NF-e e boletos de fornecedores
- Por que pagaria (hipótese): Para eliminar horas de digitação manual e reduzir erro humano no lançamento financeiro
- Alternativa paga: OMNI OCR para Notas Fiscais
- Preço publicado: não apurado (nenhum preço publicado nas fontes abertas)
- Fonte: https://omnisistema.com/servicos/ocr-notas-fiscais — trecho conferido pelo código: "3h por dia em digitação manual média por colaborador"

### Vantagem
- Alternativa simples: Digitar manualmente os campos de cada NF-e e boleto no sistema de gestão financeira da oficina.
- Vantagem concreta: Extrai campos estruturados de NF-e e boletos em lote com schema inferido, permitindo consultas exatas por agregação em vez de busca por similaridade, sem API paga ao rodar localmente.
- Maior risco: Depende de um LLM API key configurável e MongoDB no self-hosting, o que pode afastar oficinas sem suporte técnico.

### Viabilidade
- Peça técnica: sifter-ai/sifter (https://github.com/sifter-ai/sifter)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-09-17, 55 estrelas
- Execução: misto
- Requisitos: Docker Compose, MongoDB próprio e chave de API de LLM; self-hostable sob MIT
- Menor versão para uma pessoa: A menor versão self-hosted roda o Sifter via Docker Compose com MongoDB próprio e extração schema-driven usando chave de LLM, processando NF-e e boletos em lote.
- Prazo (estimativa): 2 semana(s)

### Experimento
- Entrada: 20 documentos sintéticos (10 NF-e e 10 boletos) gerados com campos conhecidos (fornecedor, número, data de emissão, valor total, CNPJ), sem dados reais de clientes
- Saída esperada: registro estruturado por documento com os campos extraídos (fornecedor, número, data, valor, CNPJ) e status de extração
- Métrica: taxa de acerto de campos extraídos por documento, comparada ao gabarito (ground truth)
- Meta de sucesso: acerto >= 90% dos campos nos 20 documentos
- Limite de reprovação: acerto < 75% dos campos nos 20 documentos

### Decisão
Decisão: CONSERTAR

- Motivo: O produto depende de chave de API de LLM e MongoDB próprio, o que conflita com a preferência por execução local sem API paga e afasta oficinas mecânicas sem suporte técnico.
- Próximo passo verificável: Simplificar o self-hosting removendo a dependência de MongoDB e testar extração em 20 documentos sintéticos (10 NF-e e 10 boletos) com meta de acerto >= 90% dos campos.

## Ranking

Licença conferida na API do GitHub antes da análise. Ideia sem licença declarada fica fora do ranking.

| Posição | Ideia | Nota | Licença | Quem paga | Semanas | Maior risco | Rodada |
|---|---|---|---|---|---|---|---|
| 1 | aakashnath/InvoiceGuard-AI | 9 | MIT | Empresa (PME/Contábil) | 2 | Alto custo de softwares proprietários | 012 |
| 2 | talonicdev/talonic-python | 9 | MIT | Empresa (PME/Contábil) | 2 | Dependência de API keys de concorrentes | 012 |
| 3 | zackees/transcribe-anything | 9 | MIT | Advogados brasileiros que transcrevem audiências e depoimentos para petições | 3 | Em computador comum sem GPU a transcrição pode ser lenta, e a instalação exige backends isolados com dependências próprias. | 021 |
| 4 | breezedeus/Pix2Text | 9 | MIT | professores de matemática e física de cursinhos preparatórios brasileiros (ENEM e vestibulares) que digitalizam provas e apostilas | 4 | A precisão pode cair em fórmulas manuscritas ou layouts complexos, e a instalação local exige conhecimento técnico; o serviço online oficial cobre apenas chinês simplificado e inglês. | 027 |
| 5 | vinta/hal-9000 | 8 | MIT | Escritórios de contabilidade e advocacia (consultoria de documentos) | não apurado | alucinações de contexto em consultas jurídicas sem ajuste fino | 002 |
| 6 | ainova-systems/operator-autopilot | 8 | MIT | Empreendedores e gestoras de PMEs (automação de tarefas) | não apurado | falhas silenciosas em automação crítica sem feedback humano | 002 |
| 7 | RavioleLabs/invoice-fixtures | 8 | MIT | Desenvolvedores/startups de IA | 2 | Dados sintéticos podem não replicar 100% a complexidade do padrão fiscal brasileiro (códigos de barra, Sefaz). | 004 |
| 8 | tinyasr | 8 | GPL-3.0 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4 | 005 |
| 9 | nampara-ai/librarian | 8 | MIT | PMEs varejistas e escritórios contábeis que acumulam PDFs | 6 semanas | Dependência de qualidade do texto de entrada | 007 |
| 10 | unified-kg-rag-on-aws | 8 | Apache-2.0 | empresa (escritório de advocacia/contabilidade) | 2 | necessidade de atualização manual do índice | 009 |
| 11 | dreamshiftdev/dreamshift | 8 | MIT | Escritórios de contabilidade e PMEs (adoção comunitária) | incerta | mercado saturado de automação | 010 |
| 12 | Macenajp/Security-Log-Analyzer | 8 | MIT | PMEs e escritórios de contabilidade (serviço de segurança e auditoria) | 6 | Necessidade de conhecimento técnico para configuração de logs em ambientes brasileiros diversificados | 011 |
| 13 | analyticTalesmith/invoice-ocr-llm-finetune | 8 | MIT | Desenvolvedor (Indie/Estúdio) | 4 | Complexidade de finetuning e falta de pesos | 012 |
| 14 | lektohq/lekto | 8 | GPL-3.0 | empresas de médio/grande porte que exigem compliance e auto-hospedagem | 4 | curva de implantação exige conhecimento técnico interno | 015 |
| 15 | metadist/synaplan | 8 | Apache-2.0 | PME que quer canal próprio no WhatsApp sem taxa mensal | 5 | Orquestração de contexto consistente across WhatsApp e e-mail usando modelos locais; risco de vazamento de dados sensíveis | 017 |
| 16 | habanada/BadgerPilot | 8 | MIT | empresa/ferramenta de dev | 8 | configuração complexa de pipelines | 018 |
| 17 | clanker-mind | 8 | MIT | PMEs que buscam automações simples sem custos de API | 0 | risco médio de hardware insuficiente para ajustes finos extensivos | 019 |
| 18 | Yu-ChangCheng/manufacturing-forecasting-framework | 8 | MIT | Pequenas fábricas de embalagens descartáveis no Brasil, por meio do comprador ou gestor de estoque que decide pedidos semanais. | 4 | A maior risco é de adoção e dados: a fábrica pode não ter histórico limpo em planilha e o modelo pode não superar a regra do ano passado em séries curtas ou muito irregulares. | 022 |
| 19 | huridocs/pdf-document-layout-analysis | 8 | Apache-2.0 | Prefeituras brasileiras que precisam cumprir exigência legal de classificação arquivística de documentos digitalizados | 4 | A maior risco é a precisão em documentos digitalizados de baixa qualidade e a adoção por servidores sem suporte técnico para operar Docker localmente. | 023 |
| 20 | vicharanashala/cp1 | 8 | MIT | Clínicas veterinárias brasileiras pequenas que recebem dezenas de mensagens repetidas por dia no WhatsApp | 4 | Exige instalar Node.js e MongoDB localmente e, para busca semântica real, configurar chaves de API rotacionadas; adoção pode ser limitada por falta de suporte técnico na clínica. | 024 |
