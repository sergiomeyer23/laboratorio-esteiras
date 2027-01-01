# Resumo da Oficina de IA

Última rodada examinada: 026
Atualizado em: 2027-01-01 18:43:22 (Brasília)

Rodada O026
Produto alvo: Caixa Fácil MEI

Funcionalidade proposta: Painel de alertas financeiros em linguagem natural que identifica runway curto, margem negativa e burn rate atípico para o MEI, com recomendações de ação

## Problema
- Problema: MEI brasileiro sem contador dedicado não interpreta indicadores como runway e burn rate, descobrindo crises de caixa tarde; apps pagos como Caixa MEI (R$19,90/mês) e Ferramentas Financeiras (R$39,90/mês) oferecem controle mas sem alertas interpretativos locais
- Fonte: https://github.com/afild/AFIS — trecho conferido pelo código: "flags financial red flags (low runway, negative margin, unusual burn), and provides actionable recommendations"

## Quem paga
- Quem paga: MEI prestador de serviço que mistura conta pessoal e do negócio e não tem contador dedicado
- Por que pagaria (hipótese): já paga por apps de controle financeiro com diagnóstico e alertas para evitar sustos de caixa
- Alternativa paga: Caixa MEI (controle financeiro com assistente MEI e diagnóstico)
- Preço publicado: R$ 19,90 /mês (plano mensal)
- Fonte: https://caixamei.app/planos — trecho conferido pelo código: "Mensal Comece hoje e cancele quando quiser. R$ 19,90 /mês"

## Vantagem
- Alternativa simples: Hoje o MEI costuma controlar fluxo de caixa em planilha ou não monitorar indicadores, descobrindo crise de caixa apenas quando o saldo acaba.
- Vantagem concreta: O painel gera alertas em linguagem natural sobre runway, margem e burn rate rodando localmente sem assinatura, enquanto Caixa MEI cobra R$19,90/mês pelo controle e diagnóstico.
- Maior risco: O MEI pode não manter dados de entrada corretos ao misturar gastos pessoais e do negócio, e heurísticas offline podem gerar alertas imprecisos sem validação contábil.

## Viabilidade
- Peça técnica: afild/AFIS (https://github.com/afild/AFIS)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-07-20, 5 estrelas
- Execução: misto
- Requisitos: Python 3.10, FastAPI, SQLite local, Chart.js; LLM Mode opcional via API key Anthropic Claude; Offline Mode rule-based sem API key
- Menor versão para uma pessoa: Menor versão usa o Offline Mode determinístico (heurísticas rule-based) do AFIS sobre SQLite local para gerar alertas em linguagem natural de runway, margem negativa e burn rate atípico, sem API externa.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 30 arquivos CSV sintéticos de MEI fictício, 10 por cenário rotulado (runway curto, margem negativa, burn rate atípico) mais 10 casos normais, com 6 a 12 meses de transações cada
- Saída esperada: alertas em linguagem natural gerados pelo Offline Mode do AFIS para cada caso
- Métrica: acurácia de detecção de alertas corretos versus rótulo conhecido do cenário
- Meta de sucesso: acurácia >= 85%
- Limite de reprovação: acurácia < 70%

## Decisão
Decisão: RECOMENDAR TESTE

- Motivo: O experimento é bem definido com 30 CSVs sintéticos rotulados por cenário e meta de acurácia >= 85%, usando apenas heurísticas offline sem API paga, o que permite validação rápida e de baixo custo.
- Próximo passo verificável: Gerar os 30 arquivos CSV sintéticos de MEI fictício (10 por cenário rotulado mais 10 normais) e rodar o Offline Mode do AFIS sobre eles, registrando acurácia de detecção versus rótulo conhecido; conclusão quando acurácia >= 85% ou < 70%.

Feito: análise para Caixa Fácil MEI
Pendente: executar o próximo passo.
Próxima tarefa: Gerar os 30 arquivos CSV sintéticos de MEI fictício (10 por cenário rotulado mais 10 normais) e rodar o Offline Mode do AFIS sobre eles, registrando acurácia de detecção versus rótulo conhecido; conclusão quando acurácia >= 85% ou < 70%.

## Páginas abertas nesta rodada
- https://github.com/mativallej/ai-expense-tracker-n8n (GitHub, 2026-10-29)
- https://github.com/gupta-ritik/ExpenseTracker (GitHub, 2026-11-26)
- https://github.com/yelinaung/expense-bot (GitHub, 2027-01-01)
- https://github.com/afild/AFIS (GitHub, 2026-07-20)
- https://caixamei.app/planos (Página web, sem data)
- https://ferramentasfinanceiras.com.br/mei (Página web, sem data)
- https://www.balancinho.com.br (Página web, sem data)
