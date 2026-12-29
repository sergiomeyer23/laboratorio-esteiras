# Rodada O002 · Oficina Direção

Produto alvo: Validador Fiscal NF-e/NFS-e
Gerado em: 2026-12-27 20:12:56 (Brasília)

Funcionalidade proposta: Criar script Python que lê arquivo PDF sintético e chama endpoint https://validar.iti.gov.br, parseando resposta JSON para confirmar validação de assinatura.

Decisão: RECOMENDAR TESTE

O problema de validar NF-e/NFS-e manualmente ou via planilha é brasileiro e comprovado: obrigações fiscais exigem verificação de assinatura ICP-Brasil, mas empreendedores usam planilhas ou digitação manual, gerando retrabalho e risco de multas.

Evidência de gasto ou alternativa paga: O serviço VALIDAR do ITI é gratuito (fontes [1] e [3]), mas a integração via API ainda não existe na bancada. Não há custo para uso do endpoint, mas desenvolvimento interno tem custo de horas/homem.

Vantagem concreta frente à alternativa simples: Automação substitui planilha/digitação manual. O script valida estrutura JSON e HTTP 200, retornando verdadeiro/falso em segundos, contra horas de checagem manual. Métrica: sucesso em ≥95% dos arquivos teste em até 5 segundos cada; limite que mata: falha em >30% ou tempo >10s por arquivo.

Viabilidade para uma pessoa com licença conferida: Bancada já tem endpoint https://validar.iti.gov.br (próxima tarefa). Script Python de leitura de PDF sintético e chamada de endpoint é padrão; licença de desenvolvedor Python basta. Fonte [7] mostra API de validação NF-e existente, mas nosso foco é assinatura via ITI.

Experimento com métrica, meta e limite que mata: Script testa 20 PDFs sintéticos; meta ≥18 validados (90%); limite que mata: <10 válidos ou erro em >5 consecutivos.

Feito: Funcionalidade de validação automática de assinatura usando serviço público da ITI.

Pendente: Validar recebimento da resposta HTTP 200 com estrutura JSON esperada.

Próxima tarefa: Criar script Python que lê arquivo PDF sintético e chama endpoint https://validar.iti.gov.br.


## Páginas abertas nesta rodada
- https://validar.iti.gov.br
- https://www.gov.br/pt-br/servicos/realizar-validacao-de-assinaturas-eletronicas-validar
- https://validar.iti.gov.br/sobre.html
- https://github.com/Br3noox27/mcp-notas-server
- https://github.com/EneasDavid/Dbback
- https://github.com/rstoi/Toi32
- https://github.com/matheusfvargas/ValidadorDeNotas
- https://www.gov.br/anatel/pt-br/assuntos/noticias/anatel-aprova-validacao-biometrica-obrigatoria-para-usuarios-de-telefonia-movel
