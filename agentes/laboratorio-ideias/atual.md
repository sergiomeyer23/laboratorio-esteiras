# Resumo do Laboratório de Ideias

Rodadas cobertas: até 030
Atualizado em: 2027-01-01 18:42:27 (Brasília)

## Última rodada (030): previsão de demanda e reposição de estoque com código aberto

Proposta: Ferramenta local de previsão de demanda para pequenas lojas de autopeças do interior do Brasil, rodando ARIMA/SARIMA a partir do histórico de vendas em CSV.

### Problema
- Problema: Lojas de autopeças de cidades pequenas perdem vendas por ruptura de estoque de itens de giro alto e imobilizam capital em peças paradas, porque planejam reposição por feeling ou planilha.
- Fonte: https://github.com/AmirhosseinHonardoust/Demand-Forecasting — trecho conferido pelo código: "select an ARIMA/SARIMA model by AIC over a small grid"

### Quem paga
- Quem paga: donos ou gestores de pequenas lojas de autopeças do interior que já investem em ferramentas de estoque e reposição
- Por que pagaria (hipótese): porque ruptura de itens de giro alto e capital parado em peças são problemas diretos de reposição, e a previsão de demanda ajuda a manter estoque enxuto
- Alternativa paga: plataforma Datup de planejamento de demanda e gestão de inventário com IA
- Preço publicado: não apurado
- Fonte: https://datup.ai/pt/blog/planejamento-de-demanda — trecho conferido pelo código: "A Datup integra seus dados e usa deep learning para prever a demanda"

### Vantagem
- Alternativa simples: Hoje a reposição é feita por feeling ou planilha, sem previsão estatística nem intervalo de confiança para cada item de giro alto.
- Vantagem concreta: Gera previsão ARIMA/SARIMA com intervalo de confiança e backtest rolling-origin rodando localmente sem API paga, mantendo o histórico de vendas em CSV dentro da loja.
- Maior risco: O repositório usa dados sintéticos e avisa que não é sistema de produção, então o maior risco é adotar sem validar com dados reais da loja e sem revisão de domínio.

### Viabilidade
- Peça técnica: AmirhosseinHonardoust/Demand-Forecasting (https://github.com/AmirhosseinHonardoust/Demand-Forecasting)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-08-10, 33 estrelas
- Execução: local
- Requisitos: Python com dependências do requirements.txt (statsmodels/pandas) e CLI demand-forecast; sem API paga citada
- Menor versão para uma pessoa: Script Python local lê histórico de vendas em CSV, seleciona ARIMA/SARIMA por AIC e gera previsão de 90 dias com intervalo de confiança
- Prazo (estimativa): 3 semana(s)

### Experimento
- Entrada: Série sintética diária de 365 dias de vendas de 20 SKUs de autopeças (padrão do repositório), split 80/20, sem dados reais de clientes.
- Saída esperada: Previsão de 30 dias com intervalo de confiança e comparação contra baseline naive/seasonal naive.
- Métrica: MAPE e RMSE do modelo ARIMA/SARIMA selecionado por AIC versus baseline naive na janela de validação.
- Meta de sucesso: MAPE do ARIMA/SARIMA <= 15% e melhoria de pelo menos 10 pontos percentuais sobre o baseline naive.
- Limite de reprovação: MAPE do ARIMA/SARIMA >= 30% ou melhoria menor que 5 pontos percentuais sobre o baseline naive.

### Decisão
Decisão: CONSERTAR

- Motivo: O conceito é viável e o nicho tem dor real, mas o repositório usa dados sintéticos e não é sistema de produção, exigindo validação com dados reais antes de uso.
- Próximo passo verificável: Obter histórico de vendas em CSV de pelo menos uma loja de autopeças real (mínimo 12 meses de vendas diárias de 20 SKUs de giro alto), rodar o pipeline ARIMA/SARIMA localmente e comparar MAPE contra baseline naive numa janela de validação de 30 dias; considerar validado se MAPE <= 15% e melhoria >= 10 pontos percentuais.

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
