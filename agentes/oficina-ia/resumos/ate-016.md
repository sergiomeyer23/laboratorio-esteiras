# Resumo da Oficina de IA

Última rodada examinada: 016
Atualizado em: 2026-12-30 00:33:01 (Brasília)

Rodada O016
Produto alvo: Caixa Fácil MEI

Funcionalidade proposta: Projeção de saldo de caixa para os próximos 90 dias com cenários what-if (atraso de recebimento de NF-e, aumento de despesa fixa) executada localmente no navegador, sem API paga.

## Problema
- Problema: MEI com receita irregular e limite anual de R$ 81 mil não consegue antecipar se terá saldo para pagar o DAS no dia 20 e fornecedores, levando a atrasos e multas.
- Fonte: https://github.com/initPM/cash-flow-forecasting — trecho conferido pelo código: "visualize their projected financial runway over 90 days"

## Quem paga
- Quem paga: MEI prestador de serviço com receita irregular que precisa antecipar saldo para pagar o DAS no dia 20 e fornecedores
- Por que pagaria (hipótese): para evitar atrasos e multas no DAS e fornecedores, antecipando se terá saldo nos próximos 90 dias
- Alternativa paga: Ferramentas Financeiras plano MEI
- Preço publicado: R$ 39,90 /mês
- Fonte: https://ferramentasfinanceiras.com.br/mei — trecho conferido pelo código: "R$ 39,90 /mês Assinar plano MEI Ver tudo que inclui"

## Vantagem
- Alternativa simples: Hoje o MEI usa planilha ou anotação manual para estimar saldo, sem simular atraso de recebimento de NF-e ou aumento de despesa fixa em tempo real.
- Vantagem concreta: Permite ajustar multipliers e toggles de transações e ver instantaneamente o impacto no saldo dos próximos 90 dias, sem depender de ferramenta paga.
- Maior risco: Exige que o MEI cadastre corretamente recorrências e valores; erros de entrada tornam a projeção inválida.

## Viabilidade
- Peça técnica: initPM/cash-flow-forecasting (https://github.com/initPM/cash-flow-forecasting)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-09-24, 20 estrelas
- Execução: local
- Requisitos: React, TypeScript, Tailwind CSS e Recharts conforme descrito no conteúdo do repositório
- Menor versão para uma pessoa: Uma página React/TypeScript que calcula saldo diário de caixa por 90 dias com cenários what-if e gráfico Recharts, rodando no navegador sem API paga.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 10 cenários sintéticos de fluxo de caixa de 90 dias com transações recorrentes e pontuais, em JSON local, sem dados reais
- Saída esperada: saldo diário recalculado e exibido no gráfico após cada ajuste de toggle ou multiplier
- Métrica: tempo de recalculation e erro do saldo final em relação ao cálculo manual de referência
- Meta de sucesso: recalculation <= 1 s em 10 de 10 cenários e erro de saldo <= 0,1% em 10 de 10
- Limite de reprovação: recalculation > 2 s ou erro > 1% em mais de 2 cenários

## Decisão
Decisão: RECOMENDAR TESTE

- Motivo: Execução local sem API paga, nicho MEI prestador de serviço definido e alternativa paga com preço publicado (R$ 39,90/mês).
- Próximo passo verificável: Implementar a página React/TypeScript com cálculo de saldo diário de 90 dias e gráfico Recharts, rodar 10 cenários sintéticos em JSON e validar recalculation <= 1 s e erro <= 0,1% do saldo final em 10 de 10.

Feito: análise para Caixa Fácil MEI
Pendente: executar o próximo passo.
Próxima tarefa: Implementar a página React/TypeScript com cálculo de saldo diário de 90 dias e gráfico Recharts, rodar 10 cenários sintéticos em JSON e validar recalculation <= 1 s e erro <= 0,1% do saldo final em 10 de 10.

## Páginas abertas nesta rodada
- https://github.com/mativallej/ai-expense-tracker-n8n (GitHub, 2026-10-29)
- https://github.com/initPM/cash-flow-forecasting (GitHub, 2026-09-24)
- https://github.com/gupta-ritik/ExpenseTracker (GitHub, 2026-11-26)
- https://github.com/Usmansagemode/daily-expenses-tracker (GitHub, 2026-03-15)
- https://www.meinocontrole.com (Página web, sem data)
- https://meicontroll.com (Página web, sem data)
- https://ferramentasfinanceiras.com.br/mei (Página web, sem data)
