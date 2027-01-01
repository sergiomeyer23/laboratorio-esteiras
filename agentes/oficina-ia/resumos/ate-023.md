# Resumo da Oficina de IA

Última rodada examinada: 023
Atualizado em: 2026-12-31 21:28:34 (Brasília)

Rodada O023
Produto alvo: Ditado Técnico

Funcionalidade proposta: ditado por voz offline com hotkey push-to-talk que insere o texto transcrito diretamente no campo ativo do sistema RIS/PACS usado pela clínica

## Problema
- Problema: radiologistas e patologistas brasileiros perdem tempo digitando laudos em sistemas RIS/PACS, aumentando fila de exames e fadiga
- Fonte: https://github.com/OpenWhispr/openwhispr — trecho conferido pelo código: "Press a hotkey, speak, and your words appear at your cursor."

## Quem paga
- Quem paga: clínicas de diagnóstico por imagem e radiologistas/patologistas no Brasil que ditam laudos em sistemas RIS/PACS
- Por que pagaria (hipótese): reduzir tempo de digitação manual de laudos, diminuir fila de exames e fadiga em rotinas de alto volume
- Alternativa paga: EchoInk Pro, ditado por voz com IA usado como alternativa paga para profissionais
- Preço publicado: $99 /mês, cobrado anualmente (plano Pro da EchoInk)
- Fonte: https://echoink.io/pt/pricing — trecho conferido pelo código: "$99 /mês, cobrado anualmente Palavras ilimitadas Tudo do plano Grátis"

## Vantagem
- Alternativa simples: Radiologistas e patologistas digitam laudos manualmente nos campos do RIS/PACS ou usam ditado pago como EchoInk Pro.
- Vantagem concreta: Ditado offline com hotkey push-to-talk insere o texto transcrito diretamente no campo ativo do sistema, reduzindo digitação e mantendo áudio local.
- Maior risco: A acurácia em termos técnicos e a compatibilidade com diferentes sistemas RIS/PACS podem limitar a adoção.

## Viabilidade
- Peça técnica: OpenWhispr/openwhispr (https://github.com/OpenWhispr/openwhispr)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-31, 14515 estrelas
- Execução: local
- Requisitos: Electron, React, TypeScript, better-sqlite3, whisper.cpp, sherpa-onnx e onnxruntime para modelos locais; opção cloud com API keys próprias
- Menor versão para uma pessoa: Usa o OpenWhispr local com hotkey push-to-talk e modelo Whisper/Parakeet para transcrever offline e inserir o texto no campo ativo do RIS/PACS.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 30 laudos radiológicos sintéticos (frases estruturadas de TC de tórax/abdome) em áudio gravado por um locutor brasileiro, com texto de referência e tempo de digitação manual medido para os mesmos 30 textos
- Saída esperada: texto transcrito inserido no campo ativo do RIS/PACS simulado para cada laudo, com tempo total registrado por laudo
- Métrica: tempo médio por laudo (segundos) comparando ditado com hotkey push-to-talk versus digitação manual
- Meta de sucesso: tempo médio com ditado <= 60% do tempo médio de digitação manual (redução >= 40%)
- Limite de reprovação: tempo médio com ditado > 80% do tempo médio de digitação manual (redução < 20%)

## Decisão
Decisão: RECOMENDAR TESTE

- Motivo: Há nicho brasileiro específico (radiologistas/patologistas em clínicas de diagnóstico por imagem), evidência de quem paga e alternativa paga com preço publicado (EchoInk Pro $99/mês), execução local sem API paga e experimento com métrica e meta realista (redução >= 40% do tempo).
- Próximo passo verificável: Executar o experimento com 30 laudos radiológicos sintéticos medindo tempo médio por laudo com ditado push-to-talk versus digitação manual; critério de conclusão: redução de tempo >= 40% (tempo com ditado <= 60% do manual).

Feito: análise para Ditado Técnico
Pendente: executar o próximo passo.
Próxima tarefa: Executar o experimento com 30 laudos radiológicos sintéticos medindo tempo médio por laudo com ditado push-to-talk versus digitação manual; critério de conclusão: redução de tempo >= 40% (tempo com ditado <= 60% do manual).

## Páginas abertas nesta rodada
- https://github.com/OpenWhispr/openwhispr (GitHub, 2026-12-31)
- https://github.com/peteonrails/voxtype (GitHub, 2026-12-31)
- https://github.com/amicalhq/amical (GitHub, 2026-12-30)
- https://github.com/hehehai/VoxtMini (GitHub, 2026-12-31)
- https://echoink.io/pt/pricing (Página web, sem data)
- https://saytotype.ai/pt (Página web, sem data)
- https://panawe.com/pt-br (Página web, sem data)
