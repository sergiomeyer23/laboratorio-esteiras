# Rodada 029 · Laboratório de Ideias

Tema: transcrição e ditado em português com modelos abertos
Gerado em: 2027-01-01 15:51:39 (Brasília)
Candidatos descartados na triagem automática (licença ou relevância): 24

Proposta: Ditado médico em tempo real rodando localmente para pronto-socorros brasileiros, transcrevendo laudos em português sem enviar áudio para a nuvem.

## Problema
- Problema: Médicos de pronto-socorro brasileiros ditam laudos em português e precisam de transcrição imediata, mas hesitam em enviar áudio de pacientes para serviços externos por causa da LGPD.
- Fonte: https://github.com/alesaccoia/VoiceStreamAI — trecho conferido pelo código: "Near-Realtime audio transcription using self-hosted Whisper and WebSocket in Python/JS"

## Quem paga
- Quem paga: Médicos de pronto-socorro brasileiros que ditam laudos e precisam de transcrição imediata sem enviar áudio de pacientes para a nuvem.
- Por que pagaria (hipótese): Eles pagariam para acelerar a produção de laudos em português mantendo o áudio local e reduzindo risco de exposição de dados de pacientes.
- Alternativa paga: TranscritorAi, serviço brasileiro de transcrição por assinatura.
- Preço publicado: R$ 9,90/mês no plano Standard ou R$ 49,90/mês no plano Pro.
- Fonte: https://transcritorai.com/planos — trecho conferido pelo código: "Standard Para uso leve e regular. R$ 9,90 /mês 100 transcrições por mês Criar conta e escolher"

## Vantagem
- Alternativa simples: Hoje o médico dita e uma secretária ou o próprio médico digita o laudo depois, ou envia áudio para um serviço de transcrição na nuvem, o que levanta preocupações com LGPD.
- Vantagem concreta: Transcrição em tempo real no próprio computador, sem enviar áudio de pacientes para a nuvem, reduzindo latência e risco de vazamento de dados sensíveis.
- Maior risco: Rodar Whisper localmente pode ser lento em computador comum sem GPU e a precisão em terminologia médica em português pode ser insuficiente sem ajuste.

## Viabilidade
- Peça técnica: alesaccoia/VoiceStreamAI (https://github.com/alesaccoia/VoiceStreamAI)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-08-13, 962 estrelas
- Execução: misto
- Requisitos: Python 3.8+, transformers, pyannote.core, pyannote.audio, websockets, asyncio, sentence-transformers, faster-whisper, navegador com JavaScript e, para Pyannote VAD, token HuggingFace; alternativa sem token usa Silero VAD com modelo Whisper pequeno.
- Menor versão para uma pessoa: Uma versão mínima roda um servidor Python local com WebSocket, VAD local e faster-whisper, exibindo a transcrição em tempo real no navegador.
- Prazo (estimativa): 4 semana(s)

## Experimento
- Entrada: 20 frases clínicas sintéticas em português geradas por TTS (voz brasileira), com texto de referência, totalizando ~3 minutos de áudio
- Saída esperada: transcrição em texto exibida no navegador com marcação de tempo de cada segmento
- Métrica: latência entre fim da fala e exibição da transcrição (segundos) e taxa de erro de palavras (WER) em português
- Meta de sucesso: latência mediana < 4 s e WER <= 15% nas 20 frases
- Limite de reprovação: latência mediana > 10 s ou WER > 30% em mais de 5 frases

## Decisão
Decisão: CONSERTAR

- Motivo: A proposta promete execução local sem nuvem, mas depende de token HuggingFace para Pyannote VAD e o experimento usa áudio sintético por TTS em vez de ditado real, não validando precisão em terminologia médica nem a experiência prática.
- Próximo passo verificável: Substituir Pyannote VAD por Silero VAD (sem token externo) e gravar 5 ditados reais de médico com consentimento para comparar WER contra as 20 frases sintéticas, verificando se a latência mediana permanece abaixo de 4 s em computador comum sem GPU.

Nota interna: 8/10

IDEIAS:
alesaccoia/VoiceStreamAI | 8 | Médicos de pronto-socorro brasileiros que ditam laudos e precisam de transcrição imediata sem enviar áudio de pacientes para a nuvem. | 4 | Rodar Whisper localmente pode ser lento em computador comum sem GPU e a precisão em terminologia médica em português pode ser insuficiente sem ajuste.

Feito: análise de alesaccoia/VoiceStreamAI
Pendente: executar o próximo passo.
Próxima tarefa: Substituir Pyannote VAD por Silero VAD (sem token externo) e gravar 5 ditados reais de médico com consentimento para comparar WER contra as 20 frases sintéticas, verificando se a latência mediana permanece abaixo de 4 s em computador comum sem GPU.

## Páginas abertas nesta rodada
- https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator (GitHub, 2026-12-18)
- https://github.com/dimastatz/whisper-flow (GitHub, 2026-12-09)
- https://github.com/alesaccoia/VoiceStreamAI (GitHub, 2026-08-13)
- https://github.com/FranckyB/Voice-Clone-Studio (GitHub, 2026-05-18)
- https://transcritorai.com/planos (Página web, sem data)
- https://sonafact.com/pt-BR/blog/quanto-custa-transcricao-por-hora (Página web, sem data)
- https://aws.amazon.com/pt/transcribe/pricing (Página web, sem data)
