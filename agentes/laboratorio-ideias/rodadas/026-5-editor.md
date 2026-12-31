# Rodada 026 · Laboratório de Ideias

Tema: agentes de IA para automação de tarefas repetitivas
Gerado em: 2026-12-31 00:42:43 (Brasília)
Candidatos descartados na triagem automática (licença ou relevância): 30

Proposta: Ferramenta local para criadores brasileiros de YouTube gerarem vídeos narrados e Shorts com legendas, thumbnails e SEO sem pagar API paga.

## Problema
- Problema: Pequenos criadores de conteúdo brasileiros gastam horas editando vídeos narrados e Shorts manualmente e não têm orçamento para ferramentas pagas de automação.
- Fonte: https://github.com/darkzOGx/youtube-automation-agent — trecho conferido pelo código: "Turn a topic, article or GitHub repository into a narrated YouTube video and vertical Shorts."

## Quem paga
- Quem paga: Criadores brasileiros de YouTube que produzem vídeos narrados e Shorts manualmente
- Por que pagaria (hipótese): Para reduzir horas de edição manual de vídeos, legendas, thumbnails e SEO
- Alternativa paga: Make, ferramenta de automação paga usada por empresas brasileiras
- Preço publicado: US$ 12 por mês, na página com cobrança anual
- Fonte: https://eupresa.ia.br/blog/quanto-custa-automacao-ia-empresa — trecho conferido pelo código: "US$ 12 por mês, na página com cobrança anual cada ação de módulo"

## Vantagem
- Alternativa simples: Criadores editam vídeos narrados e Shorts manualmente, gastando horas em corte, legenda e SEO sem automação local.
- Vantagem concreta: Gera vídeos narrados e Shorts com legendas, thumbnails e SEO rodando localmente com FFmpeg, Sharp, Kokoro ou Piper e Ollama, sem API paga.
- Maior risco: Exige Node.js 22.13+, FFmpeg local e configuração de provedores locais, o que pode dificultar a adoção inicial.

## Viabilidade
- Peça técnica: darkzOGx/youtube-automation-agent (https://github.com/darkzOGx/youtube-automation-agent)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-21, 5928 estrelas
- Execução: misto
- Requisitos: Node.js 22.13+ e npm; Sharp e FFmpeg na maquina; para narracao e assets proprios, voz e imagens locais; provedores hospedados como Gemini e OpenAI sao opcionais.
- Menor versão para uma pessoa: A menor versao roda o demo local, cria um storyboard em texto e renderiza um MP4 com Sharp e FFmpeg sem chave de API.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 10 storyboards sintéticos de 3 a 5 slides cada em shots.txt, sem dados reais de criadores
- Saída esperada: 10 MP4 narrados com legendas e thumbnails gerados localmente
- Métrica: vídeos completos (MP4 + legendas + thumbnail) gerados por hora na máquina comum
- Meta de sucesso: >= 5 vídeos completos por hora
- Limite de reprovação: < 2 vídeos completos por hora

## Decisão
Decisão: CONSERTAR

- Motivo: A evidência de quem paga ainda é indireta: Make é uma ferramenta de automação genérica e não comprova demanda específica de criadores brasileiros de YouTube por vídeos narrados e Shorts.
- Próximo passo verificável: Entrevistar 5 criadores brasileiros de YouTube que produzem vídeos narrados e Shorts para medir horas gastas em edição e disposição a pagar por automação local, com critério de conclusão: pelo menos 3 de 5 confirmarem dor recorrente e interesse em pagar.

Nota interna: 7/10

IDEIAS:
darkzOGx/youtube-automation-agent | 7 | Criadores brasileiros de YouTube que produzem vídeos narrados e Shorts manualmente | 2 | Exige Node.js 22.13+, FFmpeg local e configuração de provedores locais, o que pode dificultar a adoção inicial.

Feito: análise de darkzOGx/youtube-automation-agent
Pendente: executar o próximo passo.
Próxima tarefa: Entrevistar 5 criadores brasileiros de YouTube que produzem vídeos narrados e Shorts para medir horas gastas em edição e disposição a pagar por automação local, com critério de conclusão: pelo menos 3 de 5 confirmarem dor recorrente e interesse em pagar.

## Páginas abertas nesta rodada
- https://github.com/darkzOGx/youtube-automation-agent (GitHub, 2026-12-21)
- https://github.com/Tencent/BrowserSkill (GitHub, 2026-12-29)
- https://github.com/microsoft/RD-Agent (GitHub, 2026-12-10)
- https://github.com/wzyn20051216/solidworks-automation-skill (GitHub, 2026-12-29)
- https://humanoide.dev/blog/automacao-de-processos-com-ia (Página web, sem data)
- https://eupresa.ia.br/blog/quanto-custa-automacao-ia-empresa (Página web, sem data)
- https://valor.digital/blog/quanto-custa-implementar-ia (Página web, sem data)
