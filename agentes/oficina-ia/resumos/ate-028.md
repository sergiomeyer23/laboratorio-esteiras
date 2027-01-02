# Resumo da Oficina de IA

Última rodada examinada: 028
Atualizado em: 2027-01-02 00:31:55 (Brasília)

Rodada O028
Produto alvo: Ditado Técnico

Funcionalidade proposta: Snippets de laudo por modalidade de exame, acionados por gatilho curto e inseridos localmente no cursor do RIS/PACS.

## Problema
- Problema: Radiologistas de clínicas de imagem no Brasil perdem tempo digitando frases repetitivas de laudo técnico em sistemas RIS/PACS.
- Fonte: https://github.com/amicalhq/amical — trecho conferido pelo código: "Say a short trigger to insert longer text, such as a meeting link or an address."

## Quem paga
- Quem paga: radiologistas de clínicas de imagem no Brasil que ditam laudos técnicos repetitivos em RIS/PACS
- Por que pagaria (hipótese): para reduzir o tempo digitando frases recorrentes de laudo e evitar erros em termos técnicos, mantendo o ditado offline no cursor do sistema
- Alternativa paga: Fast Dictate (plano Pro para profissões regulamentadas)
- Preço publicado: não apurado
- Fonte: https://fastdictate.com/pt/precos — trecho conferido pelo código: "Pro Para profissões regulamentadas 19,90€ /mês + IVA faturado anualmente"

## Vantagem
- Alternativa simples: Radiologistas digitam manualmente frases repetitivas de laudo diretamente nos campos do RIS/PACS, copiando e colando de arquivos ou memorizando textos padrão.
- Vantagem concreta: Snippets acionados por gatilho curto inserem blocos de laudo no cursor do RIS/PACS localmente, sem API paga, reduzindo digitação repetitiva por exame.
- Maior risco: Adoção depende de configurar snippets por modalidade de exame e compatibilidade com o RIS/PACS da clínica, além de exigir hardware compatível para modelos locais.

## Viabilidade
- Peça técnica: amicalhq/amical (https://github.com/amicalhq/amical)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-30, 1772 estrelas
- Execução: local
- Requisitos: Node.js 24.x, pnpm 11, CMake 3.20+, macOS/Windows com modelos Whisper/Parakeet baixados uma vez; transcrição via whisper.cpp local, GPU Metal/Vulkan; serviço externo (Ollama/OpenAI-compatível) apenas opcional para formatação
- Menor versão para uma pessoa: Adaptar os snippets de voz existentes do Amical para gatilhos curtos de laudo por modalidade de exame, transcrevendo localmente com Whisper/Parakeet e inserindo o texto no cursor do RIS/PACS via push-to-talk
- Prazo (estimativa): 3 semana(s)

## Experimento
- Entrada: 20 áudios sintéticos de gatilhos curtos (ex.: 'normal tórax') associados a 20 blocos de laudo por modalidade, testados em campo de texto simulando RIS/PACS.
- Saída esperada: Texto completo do snippet inserido no cursor após reconhecimento do gatilho local.
- Métrica: Taxa de inserção correta do snippet e redução de caracteres digitados manualmente por laudo.
- Meta de sucesso: Inserção correta >= 95% e redução >= 50% dos caracteres digitados em pelo menos 18/20 casos.
- Limite de reprovação: Inserção correta < 80% ou redução < 30% reprova a proposta.

## Decisão
Decisão: PENDENTE

- Motivo: A proposta define experimento mensurável com meta clara de inserção correta >= 95% e redução >= 50% em 18/20 casos, atendendo ao nicho de radiologistas e execução local. (Rebaixado pelo código: sem preço publicado que comprove gasto.)
- Próximo passo verificável: Executar o experimento com 20 áudios sintéticos de gatilhos curtos, medir taxa de inserção correta e caracteres economizados, comparando com meta de 95%/50%.

Feito: análise para Ditado Técnico
Pendente: executar o próximo passo.
Próxima tarefa: Executar o experimento com 20 áudios sintéticos de gatilhos curtos, medir taxa de inserção correta e caracteres economizados, comparando com meta de 95%/50%.

## Páginas abertas nesta rodada
- https://github.com/peteonrails/voxtype (GitHub, 2027-01-02)
- https://github.com/amicalhq/amical (GitHub, 2026-12-30)
- https://github.com/hehehai/VoxtMini (GitHub, 2027-01-01)
- https://github.com/tover0314-w/opentypeless (GitHub, 2026-12-28)
- https://iatracker.com.br/aplicativos/speechnotes (Página web, sem data)
- https://www.dictationer.com/pt/pricing (Página web, sem data)
- https://fastdictate.com/pt/precos (Página web, sem data)
