# Resumo do Laboratório de Ideias

Rodadas cobertas: até 031
Atualizado em: 2027-01-01 21:41:43 (Brasília)

## Última rodada (031): classificação de documentos em português com modelos abertos

Proposta: Classificador local de documentos jurídicos em português para escritórios de advocacia brasileiros de pequeno porte, rodando em computador comum sem API paga.

### Problema
- Problema: Escritórios de advocacia brasileiros de pequeno porte recebem dezenas de petições, contratos e procurações por semana e perdem horas classificando manualmente por tipo de ação e cliente, atrasando prazos processuais.
- Fonte: https://github.com/marieai/marie-ai — trecho conferido pelo código: "Complex data extraction and orchestration framework designed for processing unstructured documents. It integrates AI-powered document pipelines (GenAI, LLM, VLLM) into your applications, supporting various tasks such as document cleanup, optical character recognition (OCR), classification, splitting, named entity recognition, and form processing"

### Quem paga
- Quem paga: escritórios de advocacia brasileiros de pequeno porte
- Por que pagaria (hipótese): precisam classificar petições, contratos e procurações rapidamente para cumprir prazos processuais
- Alternativa paga: Folderit, software de gestão eletrônica de documentos (GED)
- Preço publicado: não apurado (nenhum preço publicado nas fontes abertas)
- Fonte: https://www.folderit.com/pt-br — trecho conferido pelo código: "Software de gestão eletrônica de documentos (GED)"

### Vantagem
- Alternativa simples: Hoje o escritório classifica manualmente cada petição, contrato e procuração por tipo de ação e cliente, consumindo horas que atrasam prazos processuais.
- Vantagem concreta: O classificador local automatiza a triagem em português sem API paga, rodando no computador comum do escritório e liberando horas para prazos.
- Maior risco: A arquitetura agentic com DAGs e SLAs do Marie-AI pode exigir configuração e recursos além de um computador comum, dificultando a adoção por um solo desenvolvedor.

### Viabilidade
- Peça técnica: marieai/marie-ai (https://github.com/marieai/marie-ai)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-31, 98 estrelas
- Execução: misto
- Requisitos: Python; pipelines GenAI/LLM/VLLM; agentes para OCR, classificação, NER e transformação; orquestração por DAGs e jobs (hardware mínimo não documentado)
- Menor versão para uma pessoa: Menor versão: pipeline local de OCR e classificação de documentos jurídicos em português usando os agentes da Marie-AI orquestrados por DAGs, com LLM/VLLM possivelmente externo ou em GPU.
- Prazo (estimativa): 6 semana(s)

### Experimento
- Entrada: 200 documentos jurídicos em português sintéticos ou públicos (petições iniciais, contestações, recursos, procurações e contratos), sem dados reais de clientes
- Saída esperada: classe do tipo de ação e cliente associado para cada documento
- Métrica: acurácia de classificação por tipo de ação, ligada à redução de triagem manual
- Meta de sucesso: acerto >= 90% na classificação de tipo de ação em documentos do nicho
- Limite de reprovação: acerto < 75% na classificação de tipo de ação em documentos do nicho

### Decisão
Decisão: CONSERTAR

- Motivo: A arquitetura agentic com DAGs e LLM/VLLM do Marie-AI pode exigir recursos além de um computador comum, comprometendo a viabilidade para um solo desenvolvedor.
- Próximo passo verificável: Prototipar uma versão mínima com classificador de texto fine-tuned local (ex.: BERTimbau) sobre 200 documentos sintéticos e medir acurácia de tipo de ação antes de adotar a arquitetura agentic completa.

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
