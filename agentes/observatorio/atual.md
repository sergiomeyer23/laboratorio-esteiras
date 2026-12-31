# Observatório · rodada 024

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2026-12-31 00:44:21 (Brasília)

## Sinal
- O SLIM-Q-4M reduz o tamanho do GGUF Qwen3.5-2B em 16,4% (1020,7 MiB) mantendo 83,0% de acurácia e +18,5% de decode x86, enquanto o SLIM-Q-24R chega a 820,0 MiB (-32,9%) com 80,0% de acurácia.
- Fonte: https://arxiv.org/abs/2612.46551 — trecho conferido pelo código: "SLIM-Q-4M reduces Qwen3.5-2B GGUF size by 16.4% (1020.7 MiB) at 83.0% accuracy with +18.5% x86 decode"

## Consistência
O sinal é consistente para a troca tamanho-acurácia em dispositivos de borda, mas depende de kernels ARM64 e mostra trade-off de prefill.

## Ponte para o Brasil
O sinal mede tamanho e latência em x86/Pixel 7 Pro; no Brasil, dispositivos com RAM limitada e CPU ARM podem se beneficiar, mas falta evidência em português e em hardware local.

## Quem paga
- Quem paga: desenvolvedor solo ou microempresa brasileira de advocacia/contabilidade que processa dados sensíveis de clientes
- Por que pagaria (hipótese): por privacidade e custo previsível, evitando enviar dados de clientes para APIs remotas e pagando por token
- Alternativa paga: APIs de LLM remoto (OpenAI, Claude, Gemini) acessadas via HTTPS com cobrança por token
- Preço publicado: não apurado (nenhum preço publicado nas fontes abertas)
- Fonte: https://icardb.com/artigos/api-de-llm-na-pratica — trecho conferido pelo código: "você paga por uso (tipicamente por token processado) e acessa modelos state-of-the-art via HTTPS"

## Peça aberta para teste local
- Peça técnica: breezedeus/Pix2Text (https://github.com/breezedeus/Pix2Text)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-08-23, 3311 estrelas

## Contraprova
A fonte relata poda BPE ZH+EN quase sem perda, não em português, e o Pix2Text já fornece OCR local gratuito sob licença MIT.

## Direção
DESCARTADO para teste local

- Pergunta verificável: Um modelo GGUF podado com SLIM-Q-4M mantém ao menos 80% de acurácia em 200 casos de OCR de fórmulas em português no hardware-alvo?
- Próximo passo verificável: Executar benchmark local com 200 imagens de fórmulas em português, medindo acurácia e tempo de decodificação, e concluir se supera 80% sem API paga.

Feito: rodada 024 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Executar benchmark local com 200 imagens de fórmulas em português, medindo acurácia e tempo de decodificação, e concluir se supera 80% sem API paga.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.48084 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.46551 (arXiv, 2026-12-29)
- https://arxiv.org/abs/2612.44518 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.33432 (arXiv, 2026-12-20)
- https://icardb.com/artigos/api-de-llm-na-pratica (Página web, sem data)
- https://github.com/microsoft/PhiCookBook (GitHub, 2026-12-24)
- https://github.com/breezedeus/Pix2Text (GitHub, 2026-08-23)
