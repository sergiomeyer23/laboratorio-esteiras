# Rodada 005 · Viabilidade

Tema: transcrição e ditado em português com modelos abertos
Gerado em: 2026-12-28 02:01:21 (Brasília)

## Conferi o colega

### Titron
Viabilidade: Alta para PMEs no Brasil. O processamento on-device elimina custos de nuvem e atende LGPD ao manter dados no aparelho. Como peça standalone no navegador via WebAssembly ainda não está explícita nas fontes, exigiria compilação adicional, mas o código-fonte AGPL-3.0 permite essa adaptação. Custo mensal com 10 clientes: R$ 0,00 (software gratuito; custos seriam apenas de hospedagem ou infraestrutura própria, não informado). Maior risco técnico: Dependência de hardware Apple específico; tradução de LLM em tempo real em dispositivos de baixo consumo pode exigir otimização que não está detalhada nas fontes.

### Lecta Live Subtitles
Viabilidade: Moderada. O repositório demonstra viabilidade de processamento offline em hardware Apple, mas foca em português europeu. Adaptação para português brasileiro exigiria fine-tuning de modelo, que tem custo computacional, mas não taxa de serviço recorrente. Como peça no navegador: não mencionado; o projeto parece ser um macOS app. Custo mensal com 10 clientes: R$ 0,00 (software sob licença MIT, gratuito; eventuais custos de adaptação não informados). Maior risco técnico: Adaptação de modelo de reconhecimento e remoção de eco para o contexto brasileiro; sem indicação de prontidão para português do Brasil nas fontes.

### tinyasr
Viabilidade: Alta para hardware entry-level. Biblioteca leve com modelos quantizados INT4 traz ASR para Raspberry Pi e notebooks simples. Suporta 75 idiomas, incluindo português, via WebAssembly para browser, o que atende a peça "no navegador". Custo mensal com 10 clientes: R$ 0,00 (modelo download único GPL-3.0; custos seriam de suporte ou hardware, não taxas recorrentes do modelo). Maior risco técnico: Precisão em ruídos reais de ambiente brasileiro; modelos quantizados INT4 podem ter degradação de accuracy em sotaques regionais não vistos nos dados de treinamento, o que não está apurado nas fontes.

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
