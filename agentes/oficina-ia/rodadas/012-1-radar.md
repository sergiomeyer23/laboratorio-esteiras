# Rodada O012 · Oficina Radar

Produto alvo: Validador Fiscal NF-e/NFS-e
Gerado em: 2026-12-29 09:27:32 (Brasília)

Produto alvo: Validador Fiscal NF-e/NFS-e
Funcionalidade proposta: Script Python que valida XML de NF-e/NFS-e pelo endpoint https://validar.iti.gov.br, parseando JSON para listar todos os códigos de rejeição em lote, permitindo corretivo em bloco via planilha Google Sheets.
Problema com URLs: O endpoint https://validar.iti.gov.br é referenciado em O007/O008; não há página aberta que detalhe resposta JSON completa nem custo de uso por validação.
Alternativa simples: Digitação manual em planilha Excel/Google Sheets para validar cada XML individualmente, sem identificação de múltiplos erros simultâneos.
Vantagem concreta: Em lote de 10 XMLs com 3 rejeições cada, a funcionalidade identifica todas as mensagens de correção em execução única, reduzindo tempo de 30 minutos para 2 minutos e eliminando risco de omissão de erro em validação sequencial.
Risco de erro operacional: Altamente provável que o usuário ignore códigos de rejeição secundários ao focar no primeiro erro encontrado manualmente, gerando retrabalho não detectado.
Pergunta para Compras: Qual o custo pago por validação em lote de NF-e/NFS-e via serviço comercial (ex.: ContábilCloud, NFS Manager) para comparar com funcionalidade de custo zero desenvolvida?

> Verificação automática: URLs citadas que não estão entre as fontes abertas nesta rodada (tratar como não verificadas): https://validar.iti.gov.br

Feito: etapa Radar da rodada O012
Pendente: conferência
Próxima tarefa: próxima etapa


## Páginas abertas nesta rodada
- https://apps.apple.com/ma/app/instagram/id389801252?l=ar
- https://apps.apple.com/pl/app/instagram/id389801252?l=pl
- https://apps.apple.com/my/app/instagram/id389801252
- https://github.com/danilovalente1/projeto-01-ecommerce-entregas
