# Rodada 021 · Laboratório de Ideias

Tema: transcrição e ditado em português com modelos abertos
Gerado em: 2026-12-29 23:39:57 (Brasília)
Candidatos descartados na triagem automática (licença ou relevância): 23

Proposta: Ferramenta de transcrição privada em português para advogados brasileiros, sem envio de áudio para nuvem.

## Problema
- Problema: Advogados brasileiros precisam transcrever audiências e depoimentos para petições, mas serviços pagos enviam áudio para servidores externos, violando sigilo profissional.
- Fonte: https://github.com/zackees/transcribe-anything — trecho conferido pelo código: "Input a local file or url and this service will transcribe it using Whisper AI."

## Quem paga
- Quem paga: Advogados brasileiros que transcrevem audiências e depoimentos para petições
- Por que pagaria (hipótese): Precisam manter o áudio local para não violar o sigilo profissional ao enviar gravações para servidores externos, e economizam frente ao custo humano jurídico.
- Alternativa paga: VozParaTexto (transcrição por IA) ou transcritores humanos jurídicos/forenses
- Preço publicado: R$ 0,075 por minuto em planos (IA); R$ 8,00 a R$ 12,00 por minuto (humano jurídico/forense)
- Fonte: https://www.vozparatexto.com.br/blog/quanto-custa-uma-transcricao-de-audio-em-2026-guia-completo-de-precos-e-modelos — trecho conferido pelo código: "com valores partindo de apenas R$ 0,075 por minuto em planos"

## Vantagem
- Alternativa simples: Hoje advogados enviam áudio de audiências e depoimentos para serviços pagos de transcrição em nuvem ou contratam transcritores humanos, expondo o sigilo profissional.
- Vantagem concreta: A transcrição roda localmente com Whisper, sem envio de áudio para servidores externos, e gera speaker.json que particiona a conversa por quem está falando.
- Maior risco: Em computador comum sem GPU a transcrição pode ser lenta, e a instalação exige backends isolados com dependências próprias.

## Viabilidade
- Peça técnica: zackees/transcribe-anything (https://github.com/zackees/transcribe-anything)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-10-26, 1494 estrelas
- Execução: local
- Requisitos: Python; backends Whisper isolados por ambiente; GPU opcional (CUDA/Intel Arc/Mac-arm); CPU suportada; entrada arquivo local ou URL
- Menor versão para uma pessoa: CLI local que transcreve arquivo de áudio com Whisper em ambiente isolado, gerando speaker.json com diarização por falante
- Prazo (estimativa): 3 semana(s)

## Experimento
- Entrada: 10 arquivos de áudio públicos em português brasileiro (ex.: trechos do Common Voice PT-BR) com transcrições de referência e rótulos de falante, totalizando 30 minutos
- Saída esperada: transcrição em texto com speaker.json particionando falas por falante, gerada localmente sem envio de áudio à nuvem
- Métrica: WER (word error rate) em português e acurácia de diarização (falante correto por segmento)
- Meta de sucesso: WER <= 15% e acurácia de diarização >= 85% em comparação com a transcrição de referência
- Limite de reprovação: WER > 30% ou acurácia de diarização < 60% reprova a proposta

## Decisão
Decisão: SEGUIR

- Motivo: Nicho concreto de advogados brasileiros com dor documentada de sigilo profissional, preço público de concorrentes (R$0,075/min IA; R$8-12/min humano) e execução local viável com Whisper.
- Próximo passo verificável: Rodar Whisper large-v3 em 3 arquivos PT-BR do Common Voice, medir WER contra referência; prosseguir apenas se WER <= 15%.

Nota interna: 9/10

IDEIAS:
zackees/transcribe-anything | 9 | Advogados brasileiros que transcrevem audiências e depoimentos para petições | 3 | Em computador comum sem GPU a transcrição pode ser lenta, e a instalação exige backends isolados com dependências próprias.

Feito: análise de zackees/transcribe-anything
Pendente: executar o próximo passo.
Próxima tarefa: Rodar Whisper large-v3 em 3 arquivos PT-BR do Common Voice, medir WER contra referência; prosseguir apenas se WER <= 15%.

## Páginas abertas nesta rodada
- https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator (GitHub, 2026-12-18)
- https://github.com/zackees/transcribe-anything (GitHub, 2026-10-26)
- https://github.com/dimastatz/whisper-flow (GitHub, 2026-12-09)
- https://github.com/alesaccoia/VoiceStreamAI (GitHub, 2026-08-13)
- https://www.vozparatexto.com.br/blog/quanto-custa-uma-transcricao-de-audio-em-2026-guia-completo-de-precos-e-modelos (Página web, sem data)
- https://www.vozparatexto.pt/blog/quanto-custa-uma-transcricao-de-audio-em-2026-guia-completo-de-precos-e-tendenci (Página web, sem data)
- https://aws.amazon.com/pt/transcribe/pricing (Página web, sem data)
