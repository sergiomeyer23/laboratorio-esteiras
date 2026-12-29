Gerado em: 2026-12-28 02:01:44 (Brasília)

# Ordem do Engenheiro
# Vale a partir da rodada 005

## Situação
Equipe de transcrição e ditado em português com modelos abertos. tinyasr lidera com nota 8. Outras ideias (titron, lecta-live-subtitles) possuem licenças conferidas mas notas menores. tinyasr foca em quantização INT4 para hardware entry-level. Necessário definir caminho de produto viável.

## Ideias: seguir, consertar ou largar
- **titron**: LARGAR. Licença AGPL-3.0 configurada, mas foco em hardware Apple específico e falta de detalhamento de otimização para baixo consumo inviabiliza caminho de produto multiplataforma.
- **lecta-live-subtitles**: CONSERTAR. Licença MIT válida. Necessita adaptação de modelo para português brasileiro e tratamento de eco, pontos não detalhados nas fontes mas críticos para usabilidade em PMEs.
- **tinyasr**: SEGUIR. Licença GPL-3.0 conferida. Nota 8 indica maior potencial de produto. Risco centrado em precisão ambiental e degradação em sotaques regionais com quantização INT4 — necessitam de ajuste fino específico para Brasil.

## Caminhos até a próxima revisão (2 a 4)
1. Validar execução de tinyasr em hardware entry-level (Raspberry Pi/Notebooks) medindo consumo de memória e CPU sob carga de faturamento.
2. Ajustar modelo tinyasr para ruídos reais de ambiente brasileiro e sotaques regionais, testando diferentes níveis de quantização.
3. Definir estratégia de licenciamento e modelo de pagamento para micro/PMEs caso validada a precisão.

## Ordem para cada um
**Caçador**: Buscar repositórios de modelos de fala abertos já otimizados para arquiteturas ARM/Linux de baixo custo, sem dependência Apple.
**Mercado**: Pesquisar willingness-to-pay de microempreendedores brasileiros por solução de transcrição offline, xevendo custo de licenças nuvem.
**Viabilidade**: Testar tinyasr em Raspberry Pi 5 com query de faturamento simulado; reportar performance de queries vetoriais e degradação de accuracy.
**Crítico**: Revisar se ajustes finos em português brasileiro são possíveis dentro da licença GPL-3.0 sem violar termos de redistribuição.
**Editor**: Redigir briefing de produto focado em "transcrição offline em português" para PMEs, destacando economia de licenças de serviços de nuvem.

Feito: Testar execução do tinyasr em Raspberry Pi 5 e reportar performance de queries vetoriais e consumo de memória/CPU.
Pendente: Validar ajuste fino de modelo em ruídos reais de ambiente brasileiro e sotaques regionais com quantização INT4.
Próxima tarefa: Medir consumo de memória e CPU ao rodar tinyasr em hardware entry-level com carga de faturamento simulado.


## Reconferência na API do GitHub
- https://github.com/stanislav-petryashov/titron: licença AGPL-3.0, último envio 2026-12-27, estrelas 1, arquivado False
- https://github.com/artemsnigur/lecta-live-subtitles: licença MIT, último envio 2026-12-25, estrelas 0, arquivado False
- https://github.com/dkaraush/tinyasr: licença GPL-3.0, último envio 2026-12-23, estrelas 1490, arquivado False
- https://github.com/paulomoguerra/Flux: licença MIT, último envio 2026-12-18, estrelas 0, arquivado False
- https://github.com/steinbukken7321/neural-g2p-portuguese: licença MIT, último envio 2026-12-18, estrelas 0, arquivado False
- https://github.com/davi-1337/nexo-model: licença Apache-2.0, último envio 2026-12-16, estrelas 0, arquivado False
- https://github.com/fairflow/espeak-ng-pt-br: licença GPL-3.0, último envio 2026-12-14, estrelas 1, arquivado False
- https://github.com/marco-cunha-21/afi-talk: licença MIT, último envio 2026-12-09, estrelas 0, arquivado False
