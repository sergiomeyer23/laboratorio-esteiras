# Rodada 005 · Editor

Tema: transcrição e ditado em português com modelos abertos
Gerado em: 2026-12-28 02:01:21 (Brasília)

tema: Sugestões de projetos de reconhecimento de fala em português com modelos abertos.

ideias com nota e quem convenceu:
titron | 4 | PMEs e profissionais liberais (tipo de cliente: pequeno negócio) | não apurado | dependência de hardware Apple específico e otimização de LLM em dispositivos de baixo consumo não detalhada
lecta-live-subtitles | 3 | Instituições de ensino e empresas (tipo de cliente: organização) | não apurado | adaptação de modelo para português brasileiro e remoção de eco não indicada nas fontes
tinyasr | 8 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4

colleagues disagreed on: adaptabilidade de lecta-live-subtitles para português brasileiro vs. robustez técnica de tinyasr; tinyasr venceu por nota 8 e foco em quantização INT4 para hardware entry-level.

melhor ideia da rodada em 3 linhas para quem não é técnico:
Micro modelo de fala abre transcrição offline em qualquer notebook; PMEs economizam com licenças de nuvem; Funciona em português brasileiro com ruídos reais.

IDEIAS:
titron | 4 | PMEs e profissionais liberais (tipo de cliente: pequeno negócio) | não apurado | dependência de hardware Apple específico e otimização de LLM em dispositivos de baixo consumo não detalhada
lecta-live-subtitles | 3 | Instituições de ensino e empresas (tipo de cliente: organização) | não apurado | adaptação de modelo para português brasileiro e remoção de eco não indicada nas fontes
tinyasr | 8 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4

Feito: Testar execução do operator-autopilot em Raspberry Pi 5 e reportar performance de queries vetoriais.
Pendente: Validar ajuste fino de modelo em documentos jurídicos brasileiros para o repositório hal-9000.
Próxima tarefa: Medir consumo de memória e CPU ao rodar tinyasr em hardware entry-level com carga de faturamento.


## Páginas abertas nesta rodada
- https://github.com/stanislav-petryashov/titron (GitHub, 2026-12-27)
- https://github.com/artemsnigur/lecta-live-subtitles (GitHub, 2026-12-25)
- https://github.com/dkaraush/tinyasr (GitHub, 2026-12-23)
- https://github.com/paulomoguerra/Flux (GitHub, 2026-12-18)
- https://github.com/steinbukken7321/neural-g2p-portuguese (GitHub, 2026-12-18)
- https://github.com/davi-1337/nexo-model (GitHub, 2026-12-16)
- https://github.com/fairflow/espeak-ng-pt-br (GitHub, 2026-12-14)
- https://github.com/marco-cunha-21/afi-talk (GitHub, 2026-12-09)
- https://gliglish.com (Hacker News, 2023-06-07)
- https://convolive.com (Hacker News, 2025-11-04)
- https://news.ycombinator.com/item?id=2744243 (Hacker News, 2011-07-08)
- https://huggingface.co/freds0/distil-whisper-large-v3-ptbr (Página web, sem data)
- https://model.aibase.com/tag/Portuguese%20speech%20recognition (Página web, sem data)
