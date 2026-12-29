# Rodada 005 · Mercado

Tema: transcrição e ditado em português com modelos abertos
Gerado em: 2026-12-28 02:01:21 (Brasília)

## Conferi o colega

**Titron**
- **Quem pagaria:** PMEs e profissionais liberais que precisam transcrever reuniões ou atendimentos em português brasileiro sem custos recorrentes de serviços em nuvem.
- **Dor:** Alto custo de serviços de transcrição proprietários e dependência de internet para funcionamento.
- **Concorrentes:** Não há preço informado nas fontes. Referência indireta a serviços como Otter.ai, mas Titron é gratuito e on-device.
- **Regra brasileira:** LGPD exige anonimização de dados ao processar áudio de clientes; processamento on-device ajuda a atender esse requisito. Nota fiscal eletrônica não se aplica ao software open source, mas o Pix como método de pagamento para eventuais serviços associados é viável.
- **Solução boa e barata?** Sim. O projeto oferece reconhecimento on-device e tradução para português brasileiro, funcionando offline, o que elimina custos de nuvem para pequenas equipes.

**Lecta Live Subtitles**
- **Quem pagaria:** Instituições de ensino e empresas que realizam aulas ou treinamentos ao vivo, buscando reduzir custos com legendas profissionalizadas.
- **Dor:** Necessidade de legendas em tempo real sem depender de plataformas de vídeo que cobram por minuto de conteúdo.
- **Concorrentes:** Não há preço informado nas fontes. Pode competir com serviços de captioning automático pagos, mas exige hardware Apple.
- **Regra brasileira:** Igual ao Titron, o processamento offline atende LGPD ao manter os dados de áudio no dispositivo. A adaptação para português brasileiro exigiria treinamento ou fine-tuning, o que tem custo computacional, mas não taxa de serviço.
- **Solução boa e barata?** Potencialmente, se adaptado. As fontes indicam viabilidade de processamento offline em hardware comum, mas a versão atual foca em português europeu, exigindo adaptação para o contexto brasileiro.

**tinyasr**
- **Quem pagaria:** Micro e pequenas empresas, desenvolvedores de dispositivos móveis e projetos de assistive technology que precisam de ASR em recursos limitados.
- **Dor:** Inabilidade de implementar reconhecimento de fala de alta qualidade em hardware entry-level sem depender de licenças caras ou serviços em nuvem.
- **Concorrentes:** Não há preço informado nas fontes. Competiria com modelos como Whisper da OpenAI via API (pago por uso), mas tinyasr entrega o modelo para download único (~30-38 MiB).
- **Regra brasileira:** LGPD favorece o uso por processamento local. Nota fiscal para aquisição de hardware que rodará o modelo é padrão. O modelo suporta 75 idiomas, incluindo português, atendendo demanda de dictado e transcrição no Brasil sem custos recorrentes.
- **Solução boa e barata?** Sim. É destacado como essencial para dispositivos de entrada no Brasil, permitindo execução em Raspberry Pi ou notebooks simples para PMEs, dispensando internet e licenças proprietárias caras.

## Feito: Testar execução do operator-autopilot em Raspberry Pi 5 e reportar performance de queries vetoriais.
## Pendente: Validar ajuste fino de modelo em documentos jurídicos brasileiros para o repositório hal-9000.
## Próxima tarefa: Medir consumo de memória e CPU ao rodar tinyasr em hardware entry-level com carga de faturamento.

Feito: etapa Mercado da rodada 005
Pendente: conferência humana das fontes
Próxima tarefa: próxima etapa da corrente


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
