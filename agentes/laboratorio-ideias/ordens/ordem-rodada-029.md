Gerado em: 2027-01-01 15:51:39 (Brasília)

# Ordem do Engenheiro

Vale a partir da rodada 030

## Ideia da rodada 029: alesaccoia/VoiceStreamAI (CONSERTAR)

Decisão: CONSERTAR

- Motivo: A proposta promete execução local sem nuvem, mas depende de token HuggingFace para Pyannote VAD e o experimento usa áudio sintético por TTS em vez de ditado real, não validando precisão em terminologia médica nem a experiência prática.
- Próximo passo verificável: Substituir Pyannote VAD por Silero VAD (sem token externo) e gravar 5 ditados reais de médico com consentimento para comparar WER contra as 20 frases sintéticas, verificando se a latência mediana permanece abaixo de 4 s em computador comum sem GPU.

## Reconferência na API do GitHub
- Peça técnica: alesaccoia/VoiceStreamAI (https://github.com/alesaccoia/VoiceStreamAI)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-08-13, 962 estrelas
