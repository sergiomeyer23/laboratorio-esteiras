Gerado em: 2027-01-01 18:42:27 (Brasília)

# Ordem do Engenheiro

Vale a partir da rodada 031

## Ideia da rodada 030: AmirhosseinHonardoust/Demand-Forecasting (CONSERTAR)

Decisão: CONSERTAR

- Motivo: O conceito é viável e o nicho tem dor real, mas o repositório usa dados sintéticos e não é sistema de produção, exigindo validação com dados reais antes de uso.
- Próximo passo verificável: Obter histórico de vendas em CSV de pelo menos uma loja de autopeças real (mínimo 12 meses de vendas diárias de 20 SKUs de giro alto), rodar o pipeline ARIMA/SARIMA localmente e comparar MAPE contra baseline naive numa janela de validação de 30 dias; considerar validado se MAPE <= 15% e melhoria >= 10 pontos percentuais.

## Reconferência na API do GitHub
- Peça técnica: AmirhosseinHonardoust/Demand-Forecasting (https://github.com/AmirhosseinHonardoust/Demand-Forecasting)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-08-10, 33 estrelas
