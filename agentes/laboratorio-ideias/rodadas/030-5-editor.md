# Rodada 030 · Laboratório de Ideias

Tema: previsão de demanda e reposição de estoque com código aberto
Gerado em: 2027-01-01 18:42:27 (Brasília)
Candidatos descartados na triagem automática (licença ou relevância): 35

Proposta: Ferramenta local de previsão de demanda para pequenas lojas de autopeças do interior do Brasil, rodando ARIMA/SARIMA a partir do histórico de vendas em CSV.

## Problema
- Problema: Lojas de autopeças de cidades pequenas perdem vendas por ruptura de estoque de itens de giro alto e imobilizam capital em peças paradas, porque planejam reposição por feeling ou planilha.
- Fonte: https://github.com/AmirhosseinHonardoust/Demand-Forecasting — trecho conferido pelo código: "select an ARIMA/SARIMA model by AIC over a small grid"

## Quem paga
- Quem paga: donos ou gestores de pequenas lojas de autopeças do interior que já investem em ferramentas de estoque e reposição
- Por que pagaria (hipótese): porque ruptura de itens de giro alto e capital parado em peças são problemas diretos de reposição, e a previsão de demanda ajuda a manter estoque enxuto
- Alternativa paga: plataforma Datup de planejamento de demanda e gestão de inventário com IA
- Preço publicado: não apurado
- Fonte: https://datup.ai/pt/blog/planejamento-de-demanda — trecho conferido pelo código: "A Datup integra seus dados e usa deep learning para prever a demanda"

## Vantagem
- Alternativa simples: Hoje a reposição é feita por feeling ou planilha, sem previsão estatística nem intervalo de confiança para cada item de giro alto.
- Vantagem concreta: Gera previsão ARIMA/SARIMA com intervalo de confiança e backtest rolling-origin rodando localmente sem API paga, mantendo o histórico de vendas em CSV dentro da loja.
- Maior risco: O repositório usa dados sintéticos e avisa que não é sistema de produção, então o maior risco é adotar sem validar com dados reais da loja e sem revisão de domínio.

## Viabilidade
- Peça técnica: AmirhosseinHonardoust/Demand-Forecasting (https://github.com/AmirhosseinHonardoust/Demand-Forecasting)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-08-10, 33 estrelas
- Execução: local
- Requisitos: Python com dependências do requirements.txt (statsmodels/pandas) e CLI demand-forecast; sem API paga citada
- Menor versão para uma pessoa: Script Python local lê histórico de vendas em CSV, seleciona ARIMA/SARIMA por AIC e gera previsão de 90 dias com intervalo de confiança
- Prazo (estimativa): 3 semana(s)

## Experimento
- Entrada: Série sintética diária de 365 dias de vendas de 20 SKUs de autopeças (padrão do repositório), split 80/20, sem dados reais de clientes.
- Saída esperada: Previsão de 30 dias com intervalo de confiança e comparação contra baseline naive/seasonal naive.
- Métrica: MAPE e RMSE do modelo ARIMA/SARIMA selecionado por AIC versus baseline naive na janela de validação.
- Meta de sucesso: MAPE do ARIMA/SARIMA <= 15% e melhoria de pelo menos 10 pontos percentuais sobre o baseline naive.
- Limite de reprovação: MAPE do ARIMA/SARIMA >= 30% ou melhoria menor que 5 pontos percentuais sobre o baseline naive.

## Decisão
Decisão: CONSERTAR

- Motivo: O conceito é viável e o nicho tem dor real, mas o repositório usa dados sintéticos e não é sistema de produção, exigindo validação com dados reais antes de uso.
- Próximo passo verificável: Obter histórico de vendas em CSV de pelo menos uma loja de autopeças real (mínimo 12 meses de vendas diárias de 20 SKUs de giro alto), rodar o pipeline ARIMA/SARIMA localmente e comparar MAPE contra baseline naive numa janela de validação de 30 dias; considerar validado se MAPE <= 15% e melhoria >= 10 pontos percentuais.

Nota interna: 7/10

IDEIAS:
AmirhosseinHonardoust/Demand-Forecasting | 7 | donos ou gestores de pequenas lojas de autopeças do interior que já investem em ferramentas de estoque e reposição | 3 | O repositório usa dados sintéticos e avisa que não é sistema de produção, então o maior risco é adotar sem validar com dados reais da loja e sem revisão de domínio.

Feito: análise de AmirhosseinHonardoust/Demand-Forecasting
Pendente: executar o próximo passo.
Próxima tarefa: Obter histórico de vendas em CSV de pelo menos uma loja de autopeças real (mínimo 12 meses de vendas diárias de 20 SKUs de giro alto), rodar o pipeline ARIMA/SARIMA localmente e comparar MAPE contra baseline naive numa janela de validação de 30 dias; considerar validado se MAPE <= 15% e melhoria >= 10 pontos percentuais.

## Páginas abertas nesta rodada
- https://github.com/anandapurva55/nyc-taxi-forecasting (GitHub, 2026-12-22)
- https://github.com/AmirhosseinHonardoust/Demand-Forecasting (GitHub, 2026-08-10)
- https://github.com/microsoft/Templates-For-Dynamics-365-Supply-Chain-Management-Demand-Forecasting-With-Azure-Machine-Learning (GitHub, 2026-11-27)
- https://github.com/shreyamalogi/Industrial-Demand-Forecasting-Pipeline (GitHub, 2026-02-03)
- https://www.totvs.com/blog/gestao-logistica/previsao-de-demanda (Página web, sem data)
- https://www.ibm.com/br-pt/think/topics/demand-planning (Página web, sem data)
- https://datup.ai/pt/blog/planejamento-de-demanda (Página web, sem data)
