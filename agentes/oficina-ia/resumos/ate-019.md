# Resumo da Oficina de IA

Última rodada examinada: 019
Atualizado em: 2026-12-30 21:28:31 (Brasília)

Rodada O019
Produto alvo: Reposição de Estoque

Funcionalidade proposta: Simulador local de cenários de reposição que testa diferentes quantidades de pedido contra o histórico de vendas e calcula impacto em custo, ruptura e desperdício antes da compra

## Problema
- Problema: Pequenos varejistas de bairro (mercearias) sofrem ruptura ou excesso de estoque porque decidem quantidade de pedido sem simular cenários contra o histórico de vendas
- Fonte: https://github.com/FilTheo/stockcast — trecho conferido pelo código: "It maps forecasts from any model into orders, simulates their execution against historical or simulated demand"

## Quem paga
- Quem paga: Pequenos varejistas de bairro (mercearias) que já contratam sistema de gestão pago
- Por que pagaria (hipótese): Eles pagam para automatizar reposição e evitar ruptura ou excesso de estoque no balcão
- Alternativa paga: GestãoClick, sistema de reposição de estoque
- Preço publicado: Planos a partir de R$ 119 /mês no plano anual
- Fonte: https://gestaoclick.com.br/segmentos/sistema-de-reposicao-de-estoque — trecho conferido pelo código: "Planos a partir de R$ 119 /mês no plano anual"

## Vantagem
- Alternativa simples: Decidir quantidade de pedido manualmente sem simular cenários contra histórico de vendas.
- Vantagem concreta: Simula cenários de pedido localmente contra histórico real, calculando custo, ruptura e desperdício antes da compra, sem depender de serviço externo pago.
- Maior risco: Exige Python 3.10+ e instalação local; não possui interface gráfica pronta nem integração automática com fornecedores.

## Viabilidade
- Peça técnica: FilTheo/stockcast (https://github.com/FilTheo/stockcast)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2026-12-09, 14 estrelas
- Execução: local
- Requisitos: Python 3.10+, NumPy, pandas e Matplotlib
- Menor versão para uma pessoa: Simulador local que testa quantidades de pedido contra o histórico de vendas e calcula custo, ruptura e desperdício usando NumPy, pandas e Matplotlib
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: Dados sintéticos de 1 SKU com 56 dias de vendas diárias (média de 6 unidades/dia) e lead time de 3 dias
- Saída esperada: Tabela de cenários com quantidade de pedido, rupturas, desperdício e custo de estoque por cenário
- Métrica: Redução percentual de rupturas (stockouts) em relação ao baseline de pedido fixo
- Meta de sucesso: Redução >= 30% de rupturas no melhor cenário simulado
- Limite de reprovação: Redução < 10% de rupturas no melhor cenário simulado

## Decisão
Decisão: RECOMENDAR TESTE

- Motivo: A funcionalidade roda localmente sem API paga, ataca um nicho brasileiro específico (mercearias de bairro), tem evidência concreta de quem paga (GestãoClick a partir de R$ 119/mês) e possui experimento definido com meta mensurável (redução >= 30% de rupturas).
- Próximo passo verificável: Implementar o simulador em Python 3.10+ com NumPy, pandas e Matplotlib usando dados sintéticos de 1 SKU (56 dias, média de 6 unidades/dia, lead time de 3 dias) e medir a redução percentual de rupturas no melhor cenário contra o baseline de pedido fixo; concluir se atingir >= 30%.

Feito: análise para Reposição de Estoque
Pendente: executar o próximo passo.
Próxima tarefa: Implementar o simulador em Python 3.10+ com NumPy, pandas e Matplotlib usando dados sintéticos de 1 SKU (56 dias, média de 6 unidades/dia, lead time de 3 dias) e medir a redução percentual de rupturas no melhor cenário contra o baseline de pedido fixo; concluir se atingir >= 30%.

## Páginas abertas nesta rodada
- https://github.com/aasimansari1/Sales-Forecasting-System (GitHub, 2026-08-23)
- https://github.com/frePPLe/odoo (GitHub, 2026-12-23)
- https://github.com/shreyamalogi/Industrial-Demand-Forecasting-Pipeline (GitHub, 2026-02-03)
- https://github.com/FilTheo/stockcast (GitHub, 2026-12-09)
- https://contluc.com/guias/planilha-controle-de-estoque (Página web, sem data)
- https://gestaoclick.com.br/segmentos/sistema-de-reposicao-de-estoque (Página web, sem data)
- https://www.administrefacil.com.br/modelos-de-documentos/797-modelo-de-planilha-para-controle-de-estoques-tempo-para-reposicao-de-estoque (Página web, sem data)
