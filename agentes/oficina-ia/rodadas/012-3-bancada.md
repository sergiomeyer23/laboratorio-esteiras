# Rodada O012 · Oficina Bancada

Produto alvo: Validador Fiscal NF-e/NFS-e
Gerado em: 2026-12-29 09:27:32 (Brasília)

Fato: O endpoint https://validar.iti.gov.br é referenciado em O007/O008; não há página aberta que detalhe resposta JSON completa nem custo de uso por validação (Fonte: Radar).

Fato: A alternativa simples é digitação manual em planilha Excel/Google Sheets para validar cada XML individualmente, sem identificação de múltiplos erros simultâneos (Fonte: Radar).

Hipótese: O custo pago por validação em lote de NF-e/NFS-e via serviço comercial (ex.: ContábilCloud, NFS Manager) seria comparável ao custo zero da funcionalidade desenvolvida, mas não há fonte que divulgue preço por validação (Fonte: Radar).

Motivo principal para não pagar: Não há evidência de gasto público pelo serviço comercial; a alternativa simples (planilha/digitação manual) não possui custo licença conhecido, apenas tempo humano, o que torna a proposta de validação em lote sem custo adicional vantajosa frente ao pagamento de serviço terceirizado sem custo mensal divulgado (Fonte: Radar).

Objeção à Bancada: A funcionalidade propõe ganho de tempo (30 min para 2 min) em lote, mas não demonstra redução de custo operacional frente à digitação manual se o público já utiliza planilhas gratuitas; sem comprovação de que o custo de manutenção do script Python justifica a adoção sobre a planilha existente, a rodada não deve ser aprovada por falta de vantagem concreta de custo-benefício.

Proposta de funcionalidade testável:

Entrada: Lote de 10 XMLs de NF-e/NFS-e contendo 3 rejeições cada (ex.: "100", "210", "215").

Saída esperada: JSON estruturado listando todos os códigos de rejeição únicos encontrados no lote, ordenados por frequência, prontos para exportação para planilha Google Sheets.

Métrica principal: Precisão de identificação de todos os códigos de rejeição em execução única vs. digitação manual sequencial. Meta: 100% de acerto na lista completa de códigos.

Número que prova sucesso: 70% de acerto na lista completa de códigos de rejeição em lote único.

Resultado que mata a funcionalidade: Menor que 70% de acerto na identificação de códigos de rejeição, indicando que o script falha em parsear respostas complexas ou ignora rejeições subsequentes ao primeiro erro.

Suposição mais frágil: O endpoint https://validar.iti.gov.br retorna estrutura JSON padronizada suficiente para extração automática de todos os códigos de rejeição sem exigir tratamento manual por XML.

> Verificação automática: URLs citadas que não estão entre as fontes abertas nesta rodada (tratar como não verificadas): https://validar.iti.gov.br

Feito: etapa Bancada da rodada O012
Pendente: conferência
Próxima tarefa: próxima etapa


## Páginas abertas nesta rodada
- https://apps.apple.com/ma/app/instagram/id389801252?l=ar
- https://apps.apple.com/pl/app/instagram/id389801252?l=pl
- https://apps.apple.com/my/app/instagram/id389801252
- https://github.com/danilovalente1/projeto-01-ecommerce-entregas
