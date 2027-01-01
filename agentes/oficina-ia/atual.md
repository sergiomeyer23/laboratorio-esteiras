# Resumo da Oficina de IA

Última rodada examinada: 024
Atualizado em: 2027-01-01 00:50:16 (Brasília)

Rodada O024
Produto alvo: Reposição de Estoque

Funcionalidade proposta: Detecção de anomalias de demanda por SKU com Isolation Forest para ajustar estoque de segurança em picos atípicos.

## Problema
- Problema: Pequenos varejistas brasileiros com vendas irregulares, como lojas de conveniência, sofrem ruptura em picos inesperados e perda de vendas.
- Fonte: https://github.com/aasimansari1/Sales-Forecasting-System — trecho conferido pelo código: "Monthly seasonality bars, day-of-week radar, Isolation Forest anomaly detection table."

## Quem paga
- Quem paga: pequenos varejistas brasileiros com vendas irregulares, como lojas de conveniência
- Por que pagaria (hipótese): porque sofrem ruptura em picos inesperados e perda de vendas, e já pagam por software de gestão de estoque
- Alternativa paga: GestãoClick, sistema de reposição de estoque integrado com vendas
- Preço publicado: Planos a partir de R$ 119 /mês no plano anual
- Fonte: https://gestaoclick.com.br/segmentos/sistema-de-reposicao-de-estoque — trecho conferido pelo código: "Planos a partir de R$ 119 /mês no plano anual · Teste grátis por 10 dias, sem cartão"

## Vantagem
- Alternativa simples: Hoje o varejista usa média móvel simples ou contagem manual, sem distinguir picos atípicos de demanda normal por SKU.
- Vantagem concreta: Identifica automaticamente anomalias de demanda por SKU e recalcula o estoque de segurança, reduzindo ruptura em picos inesperados.
- Maior risco: Exige histórico de vendas suficiente por SKU e integração com o sistema de gestão; roda localmente sob licença MIT, sem API paga.

## Viabilidade
- Peça técnica: aasimansari1/Sales-Forecasting-System (https://github.com/aasimansari1/Sales-Forecasting-System)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-08-23, 82 estrelas
- Execução: local
- Requisitos: Docker recomendado, backend e frontend em desenvolvimento local, TensorFlow/Keras em CPU, XGBoost, Prophet, ARIMA, upload de CSV/XLSX
- Menor versão para uma pessoa: A menor versão executa Isolation Forest sobre histórico de vendas em CSV para detectar picos atípicos de demanda e ajustar estoque de segurança, rodando localmente em Python sem API paga.
- Prazo (estimativa): 4 semana(s)

## Experimento
- Entrada: Histórico sintético de 60 dias para 5 SKUs, com 10 picos atípicos injetados manualmente.
- Saída esperada: Flags de anomalia por dia e SKU e estoque de segurança recalculado para SKUs com pico.
- Métrica: Recall de detecção dos picos atípicos injetados.
- Meta de sucesso: Recall >= 80% dos picos injetados detectados.
- Limite de reprovação: Recall < 60% reprova a proposta.

## Decisão
Decisão: RECOMENDAR TESTE

- Motivo: A proposta é local, mensurável e atende a dor de varejistas brasileiros com vendas irregulares, com alternativa paga publicada.
- Próximo passo verificável: Executar o experimento com histórico sintético de 60 dias para 5 SKUs e 10 picos atípicos, medindo recall de detecção; conclusão quando o recall atingir pelo menos 80%.

Feito: análise para Reposição de Estoque
Pendente: executar o próximo passo.
Próxima tarefa: Executar o experimento com histórico sintético de 60 dias para 5 SKUs e 10 picos atípicos, medindo recall de detecção; conclusão quando o recall atingir pelo menos 80%.

## Páginas abertas nesta rodada
- https://github.com/aasimansari1/Sales-Forecasting-System (GitHub, 2026-08-23)
- https://github.com/frePPLe/odoo (GitHub, 2026-12-23)
- https://github.com/shreyamalogi/Industrial-Demand-Forecasting-Pipeline (GitHub, 2026-02-03)
- https://github.com/Ashok-777/Demand-Forecasting-in-Retail (GitHub, 2026-01-23)
- https://contluc.com/guias/planilha-controle-de-estoque (Página web, sem data)
- https://gestaoclick.com.br/segmentos/sistema-de-reposicao-de-estoque (Página web, sem data)
- https://www.administrefacil.com.br/modelos-de-documentos/797-modelo-de-planilha-para-controle-de-estoques-tempo-para-reposicao-de-estoque (Página web, sem data)
