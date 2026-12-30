# Rodada 022 · Laboratório de Ideias

Tema: previsão de demanda e reposição de estoque com código aberto
Gerado em: 2026-12-30 00:32:16 (Brasília)
Candidatos descartados na triagem automática (licença ou relevância): 35

Proposta: Ferramenta local de previsão de demanda e reposição para pequenas fábricas de embalagens descartáveis no Brasil

## Problema
- Problema: Compradores de embalagens decidem pedidos semanais pela regra do ano passado, gerando excesso de estoque ou falta em picos sazonais
- Fonte: https://github.com/Yu-ChangCheng/manufacturing-forecasting-framework — trecho conferido pelo código: "Open a spreadsheet, choose a product, and see the forecasts you could have made before orders arrived."

## Quem paga
- Quem paga: Pequenas fábricas de embalagens descartáveis no Brasil, por meio do comprador ou gestor de estoque que decide pedidos semanais.
- Por que pagaria (hipótese): Para reduzir excesso de estoque e falta em picos sazonais, testando pedidos com histórico local e sem depender de ERP caro.
- Alternativa paga: ERP ou sistema de gestão com previsão de demanda, como a TOTVS citada nas fontes como aliado na gestão de estoque.
- Preço publicado: não apurado
- Fonte: https://www.totvs.com/blog/gestao-logistica/previsao-de-demanda — trecho conferido pelo código: "A previsão de demanda é uma ferramenta essencial para o planejamento estratégico"

## Vantagem
- Alternativa simples: Hoje o comprador decide o pedido semanal pela regra do ano passado, sem comparar com um modelo nem testar cenários de estoque e frete.
- Vantagem concreta: A ferramenta permite replay cronológico com o histórico próprio, comparando a regra do ano passado com Random Forest e testando pedidos com estoque e frete antes de comprar, como no exemplo em que o modelo previu 120 cartons contra 90 do ano passado.
- Maior risco: A maior risco é de adoção e dados: a fábrica pode não ter histórico limpo em planilha e o modelo pode não superar a regra do ano passado em séries curtas ou muito irregulares.

## Viabilidade
- Peça técnica: Yu-ChangCheng/manufacturing-forecasting-framework (https://github.com/Yu-ChangCheng/manufacturing-forecasting-framework)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-16, 78 estrelas
- Execução: local
- Requisitos: Python e Random Forest; app local com planilha; 'não documentado' além disso no conteúdo
- Menor versão para uma pessoa: A menor versão roda um app local em Python que lê uma planilha de histórico de vendas e gera previsão mensal de demanda com Random Forest e baselines transparentes.
- Prazo (estimativa): 4 semana(s)

## Experimento
- Entrada: Histórico sintético de 24 meses de demanda mensal para 3 SKUs de embalagens descartáveis (copos, pratos, bandejas), totalizando 72 registros, com sazonalidade e picos simulados
- Saída esperada: Previsão do mês seguinte para cada SKU, comparando a regra 'mesmo mês do ano passado' com o Random Forest, mais erro absoluto de cada abordagem
- Métrica: MAPE (erro percentual absoluto médio) da previsão mensal por SKU
- Meta de sucesso: MAPE do modelo <= 15% e redução de pelo menos 20% em relação ao MAPE da regra do ano passado
- Limite de reprovação: MAPE do modelo >= MAPE da regra do ano passado ou MAPE do modelo > 30%

## Decisão
Decisão: SEGUIR

- Motivo: Nichos de pequenas fábricas de embalagens descartáveis têm dor concreta de reposição e o experimento mede MAPE com meta realista usando histórico local.
- Próximo passo verificável: Implementar app local em Python com Random Forest e replay cronológico nos 24 meses sintéticos de 3 SKUs, calcular MAPE do modelo e da regra do ano passado, concluindo quando o MAPE do modelo for <=15% e 20% menor que a regra.

Nota interna: 8/10

IDEIAS:
Yu-ChangCheng/manufacturing-forecasting-framework | 8 | Pequenas fábricas de embalagens descartáveis no Brasil, por meio do comprador ou gestor de estoque que decide pedidos semanais. | 4 | A maior risco é de adoção e dados: a fábrica pode não ter histórico limpo em planilha e o modelo pode não superar a regra do ano passado em séries curtas ou muito irregulares.

Feito: análise de Yu-ChangCheng/manufacturing-forecasting-framework
Pendente: executar o próximo passo.
Próxima tarefa: Implementar app local em Python com Random Forest e replay cronológico nos 24 meses sintéticos de 3 SKUs, calcular MAPE do modelo e da regra do ano passado, concluindo quando o MAPE do modelo for <=15% e 20% menor que a regra.

## Páginas abertas nesta rodada
- https://github.com/Yu-ChangCheng/manufacturing-forecasting-framework (GitHub, 2026-12-16)
- https://github.com/anandapurva55/nyc-taxi-forecasting (GitHub, 2026-12-22)
- https://github.com/AmirhosseinHonardoust/Demand-Forecasting (GitHub, 2026-08-10)
- https://github.com/microsoft/Templates-For-Dynamics-365-Supply-Chain-Management-Demand-Forecasting-With-Azure-Machine-Learning (GitHub, 2026-11-27)
- https://www.totvs.com/blog/gestao-logistica/previsao-de-demanda (Página web, sem data)
- https://warehouse-wise.com/pt-br/o-que-e-previsao-de-demanda-metodos-e-como-fazer (Página web, sem data)
- https://foccoerp.com.br/blog/previsao-de-demanda (Página web, sem data)
