# Resumo da Oficina de IA

Última rodada examinada: 018
Atualizado em: 2026-12-30 18:24:29 (Brasília)

Rodada O018
Produto alvo: Ditado Técnico

Funcionalidade proposta: Lista de vocabulário técnico por especialidade (ex.: radiologia), lida pelo Whisper/Parakeet durante a transcrição local para reduzir erros em termos como 'atelectasia' e 'consolidação'.

## Problema
- Problema: Radiologistas e peritos médicos no Brasil perdem tempo corrigindo transcrições com termos técnicos em português, e ditados errados em laudos podem causar retrabalho ou risco clínico.
- Fonte: https://github.com/anomalyco/hex — trecho conferido pelo código: "Vocabulary is one list of names Hex should know; Whisper and Qwen3-ASR read it while transcribing"

## Quem paga
- Quem paga: Radiologistas e peritos médicos que ditam laudos técnicos em clínicas privadas brasileiras
- Por que pagaria (hipótese): Eles já pagam por ferramentas de ditado por voz para reduzir digitação e ganhar tempo em laudos.
- Alternativa paga: SnailText Pro (ditado por voz com modelos locais avançados)
- Preço publicado: SnailText Pro: $7.49 / mês
- Fonte: https://snailtext.app/pt/pricing — trecho conferido pelo código: "Pro $7.49 / mês cobrança mensal · cancele quando quiser"

## Vantagem
- Alternativa simples: Hoje radiologistas e peritos digitam ou ditam em editores genéricos e corrigem manualmente termos técnicos como 'atelectasia' e 'consolidação' em cada laudo.
- Vantagem concreta: A lista de vocabulário por especialidade é lida pelo Whisper/Parakeet durante a transcrição local, reduzindo erros em termos técnicos sem enviar áudio ou texto para fora da máquina.
- Maior risco: O ganho depende da curadoria e cobertura da lista por especialidade e do download inicial do modelo de fala, podendo não cobrir variantes regionais ou abreviações não cadastradas.

## Viabilidade
- Peça técnica: anomalyco/hex (https://github.com/anomalyco/hex)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-30, 12601 estrelas
- Execução: local
- Requisitos: computador comum com Mac, Windows ou Linux; modelo de fala baixado no primeiro run; nada de API paga
- Menor versão para uma pessoa: A menor versão mantém uma lista de termos técnicos por especialidade e a injeta no Whisper ou Parakeet local durante a transcrição
- Prazo (estimativa): 3 semana(s)

## Experimento
- Entrada: 100 áudios sintéticos em português com frases de laudo radiológico contendo 20 termos técnicos (atelectasia, consolidação, derrame pleural, entre outros), gerados por TTS local.
- Saída esperada: Transcrição gerada pelo Whisper ou Parakeet com a lista de vocabulário por especialidade habilitada e desabilitada, em duas execuções comparáveis.
- Métrica: Taxa de acerto dos termos técnicos nas transcrições, comparando execução com vocabulário habilitado versus desabilitado.
- Meta de sucesso: Acerto de termos técnicos >= 90% com o vocabulário habilitado.
- Limite de reprovação: Acerto de termos técnicos < 75% com o vocabulário habilitado.

## Decisão
Decisão: RECOMENDAR TESTE

- Motivo: A funcionalidade ataca uma dor concreta de radiologistas e peritos brasileiros, tem alternativa paga com preço publicado e pode ser validada localmente sem custo de API.
- Próximo passo verificável: Implementar MVP com lista de 20 termos técnicos de radiologia e rodar o experimento com 100 áudios sintéticos em português, medindo acerto com e sem vocabulário habilitado; conclusão quando a taxa for >=90%.

Feito: análise para Ditado Técnico
Pendente: executar o próximo passo.
Próxima tarefa: Implementar MVP com lista de 20 termos técnicos de radiologia e rodar o experimento com 100 áudios sintéticos em português, medindo acerto com e sem vocabulário habilitado; conclusão quando a taxa for >=90%.

## Páginas abertas nesta rodada
- https://github.com/anomalyco/hex (GitHub, 2026-12-30)
- https://github.com/OpenWhispr/openwhispr (GitHub, 2026-12-30)
- https://github.com/peteonrails/voxtype (GitHub, 2026-12-30)
- https://github.com/amicalhq/amical (GitHub, 2026-12-30)
- https://snailtext.app/pt/pricing (Página web, sem data)
- https://echoink.io/pt/pricing (Página web, sem data)
- https://speechify.com/pt/pricing (Página web, sem data)
