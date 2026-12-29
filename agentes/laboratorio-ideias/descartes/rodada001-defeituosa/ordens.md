Gerado em: 2026-12-27 20:05:24 (Brasília)

# Ordem do Engenheiro
Vale a partir da rodada 001

## Situação
Equipe confirmou viabilidade técnica de projetos RAG local para hardware comum no Brasil após discussão sobre requisitos de GPU e memória. Bowerbird (8) e NoteScout RAG (7) rodam em notebooks comuns graças à otimização de modelos menores. Avenlo (6) exige configurações mais altas. Não validar requisitos de hardware previamente foi erro da equipe.

## Ideias: seguir, consertar ou largar
- **Bowerbird**:seguir. Viável produto local-first com MIT license.
- **NoteScout RAG**:consertar. Risco de incompatibilidade com updates de LLM; verificar compatibilidade com LlamaCPP recente e usar LiteLLM como ponte.
- **Avenlo**:largar. Alto consumo de memória RAM inviável para PCs comuns no Brasil sem upgrades.

## Caminhos até a próxima revisão (2 a 4)
1. Testar execução do Bowerbird em notebooks com GPU integrada Intel/AMD comum no Brasil.
2. Verificar compatibilidade do NoteScout RAG com a última versão do LlamaCPP após updates recentes.
3. Avaliar se arquitetura LiteLLM pode reduzir risco de incompatibilidade no NoteScout RAG.

## Ordem para cada um
- **Caçador**: Testar Bowerbird em notebooks com GPU integrada comuns no Brasil; mapear demanda de pequenos negócios por assistentes de documentos locais.
- **Mercado**: Descrever como cada projeto resolve problema específico de consultoria e compliance regulatório local sem dependência de nuvem.
- **Viabilidade**: Avaliar se modelo Qwen2.5 local pode reduzir requisitos de memória do Avenlo; testar execução real em hardware brasileiro.
- **Crítico**: Revisar licenças MIT e comunitárias para garantir sustentabilidade do Bowerbird e NoteScout RAG; verificar licenças sem declaração (NoteScout, Avenlo).
- **Editor**: Finalizar documento descrevendo viabilidade de produtos RAG local com baixo custo para pequenos negócios.

Feito: ordem gravada
Pendente: nada
Próxima tarefa: próxima revisão


## Reconferência na API do GitHub
- https://github.com/guibesp/ai-data-platform: licença MIT, último envio 2026-12-27, estrelas 0, arquivado False
- https://github.com/tosindupeolayebi/NoteScout_RAG: licença SEM LICENÇA DECLARADA, último envio 2026-12-27, estrelas 0, arquivado False
- https://github.com/jolovicdev/bowerbird: licença MIT, último envio 2026-12-27, estrelas 23, arquivado False
- https://github.com/eduarduque/ai-research-system: licença MIT, último envio 2026-12-27, estrelas 0, arquivado False
- https://github.com/Hapibit/Avenlo: licença SEM LICENÇA DECLARADA, último envio 2026-12-27, estrelas 1, arquivado False
- https://github.com/Panolix/Lore: licença NOASSERTION, último envio 2026-12-27, estrelas 1, arquivado False
- https://github.com/HuszarosMark/flintbox: licença MIT, último envio 2026-12-27, estrelas 2, arquivado False
- https://github.com/MuhammadSadiyev/zllm: licença NOASSERTION, último envio 2026-12-27, estrelas 35, arquivado False
