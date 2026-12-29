Gerado em: 2026-12-28 14:04:43 (Brasília)

# Ordem do Engenheiro
# Vale a partir da rodada 009

## Situação
Equipe avaliou três ideias RAG local para PMEs no Brasil. O Crítico validou notas e licenças via API do GitHub. unified-kg-rag-on-aws (8) e sentinel-rag (7) são empresas; simple-local-rag (5) é varejo. Duas ideias têm licença não declarada fora do ranking.

## Ideias: seguir, consertar ou largar
- unified-kg-rag-on-aws: **seguir** (licença Apache-2.0 confirmada; risco operacional de atualização manual do índice é resolúvel).
- sentinel-rag: **consertar** (licença MIT confirmada; complexidade de sincronização de políticas exige arquitetura própria).
- simple-local-rag: **largar** (sem nota no ranking por falta de interface amigável e não ser prioridade para comércios).

## Caminhos até a próxima revisão (2 a 4)
1. unified-kg-rag-on-aws: automatizar atualização do índice via webhook a cada alteração de documento no S3.
2. sentinel-rag: implementar validador de políticas simples para reduzir complexidade de sincronização.
3. simple-local-rag: não aplicar; recursos direcionados às duas ideias acima.

## Ordem para cada um
- **Caçador**: validar protótipo de automação de índice para unified-kg-rag-on-aws.
- **Mercado**: contatar dois escritórios de advocacia para teste pilotado de sentinel-rag.
- **Viabilidade**: analisar custo de infraestrutura para execução local RAG com LGPD compliance.
- **Crítico**: reavaliar notas após implementação do caminho 1 e 2.
- **Editor**: gerar documento de requisitos técnicos para a próxima rodada.

Feito: ordem gravada
Pendente: nada
Próxima tarefa: próxima revisão


## Reconferência na API do GitHub
- https://github.com/awslabs/unified-kg-rag-on-aws: licença Apache-2.0, último envio 2026-12-28, estrelas 51, arquivado False
- https://github.com/actionazero/glm-desktop: licença MIT, último envio 2026-12-28, estrelas 0, arquivado False
- https://github.com/Bahabie/sentinel-rag: licença MIT, último envio 2026-12-28, estrelas 0, arquivado False
- https://github.com/anish3565/Product_Research_AI_Agent: licença SEM LICENÇA DECLARADA, último envio 2026-12-28, estrelas 0, arquivado False
- https://github.com/ZiadLeydham/student-performance-prediction: licença SEM LICENÇA DECLARADA, último envio 2026-12-28, estrelas 0, arquivado False
- https://github.com/H12m60/CampusMind-AI: licença SEM LICENÇA DECLARADA, último envio 2026-12-28, estrelas 0, arquivado False
- https://github.com/redd34/Semdis: licença MIT, último envio 2026-12-28, estrelas 2, arquivado False
