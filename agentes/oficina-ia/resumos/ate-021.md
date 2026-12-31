# Resumo da Oficina de IA

Última rodada examinada: 021
Atualizado em: 2026-12-31 15:41:27 (Brasília)

Rodada O021
Produto alvo: Caixa Fácil MEI

Funcionalidade proposta: Importação de extrato bancário em PDF com extração e categorização automática das transações em despesa pessoal versus despesa do negócio, executada localmente com modelo on-device

## Problema
- Problema: MEI mistura despesas pessoais e empresariais no mesmo extrato bancário, dificultando a apuração do lucro real e a declaração correta do DAS
- Fonte: https://github.com/Usmansagemode/daily-expenses-tracker — trecho conferido pelo código: "PDF import - Upload a bank statement and Gemini extracts transactions, parses amounts, and categorizes them"

## Quem paga
- Quem paga: Microempreendedor Individual (MEI) que mistura despesas pessoais e empresariais no mesmo extrato bancário
- Por que pagaria (hipótese): Precisa separar despesas para apurar lucro real e declarar corretamente o DAS, e já paga por apps de controle financeiro para MEI
- Alternativa paga: Caixa MEI, app de controle financeiro para MEI
- Preço publicado: R$ 19,90 /mês no plano mensal
- Fonte: https://caixamei.app/planos — trecho conferido pelo código: "Mensal Comece hoje e cancele quando quiser. R$ 19,90 /mês"

## Vantagem
- Alternativa simples: Hoje o MEI confere cada linha do extrato manualmente e anota em planilha ou caderno, separando despesa pessoal de despesa do negócio.
- Vantagem concreta: Automatiza a extração e classificação das transações do PDF do extrato localmente, reduzindo digitação e erros na apuração do lucro real e do DAS.
- Maior risco: A extração pode falhar com layouts diferentes de extratos bancários ou categorizações ambíguas entre despesa pessoal e do negócio.

## Viabilidade
- Peça técnica: Usmansagemode/daily-expenses-tracker (https://github.com/Usmansagemode/daily-expenses-tracker)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-03-15, 8 estrelas
- Execução: depende de serviço externo
- Requisitos: Node.js v18+, pnpm, Supabase (banco de dados) e Google Gemini API key para extração de PDF
- Menor versão para uma pessoa: A menor versão usaria o repositório base com Supabase e Gemini API para extração de transações de PDF, exigindo chave de API paga e banco hospedado.
- Prazo (estimativa): 4 semana(s)

## Experimento
- Entrada: 50 PDFs sintéticos de extrato bancário de MEI, cada um com 20 transações rotuladas (pessoal ou empresarial), totalizando 1000 transações
- Saída esperada: lista de transações extraídas com data, descrição, valor e classificação pessoal/empresarial
- Métrica: taxa de acerto da classificação pessoal versus empresarial sobre as transações extraídas
- Meta de sucesso: acerto de classificação >= 85% e extração correta de campos >= 95%
- Limite de reprovação: acerto de classificação < 70% ou extração correta de campos < 80%

## Decisão
Decisão: PENDENTE

- Motivo: A funcionalidade promete execução local/on-device, mas os requisitos e implementação dependem de Supabase e Google Gemini API (serviços externos pagos), contradizendo a diretriz de preferir execução local sem API paga; além disso, a alternativa paga citada (Caixa MEI) tem nome confusamente similar ao produto alvo.
- Próximo passo verificável: Validar se a extração e classificação de transações podem ser realizadas 100% localmente sem API paga, refazendo os requisitos de forma consistente, antes de iniciar o experimento com os 50 PDFs sintéticos.

Feito: análise para Caixa Fácil MEI
Pendente: executar o próximo passo.
Próxima tarefa: Validar se a extração e classificação de transações podem ser realizadas 100% localmente sem API paga, refazendo os requisitos de forma consistente, antes de iniciar o experimento com os 50 PDFs sintéticos.

## Páginas abertas nesta rodada
- https://github.com/mativallej/ai-expense-tracker-n8n (GitHub, 2026-10-29)
- https://github.com/gupta-ritik/ExpenseTracker (GitHub, 2026-11-26)
- https://github.com/Usmansagemode/daily-expenses-tracker (GitHub, 2026-03-15)
- https://github.com/yelinaung/expense-bot (GitHub, 2026-12-31)
- https://caixamei.app/planos (Página web, sem data)
- https://meicontroll.com (Página web, sem data)
- https://www.balancinho.com.br (Página web, sem data)
