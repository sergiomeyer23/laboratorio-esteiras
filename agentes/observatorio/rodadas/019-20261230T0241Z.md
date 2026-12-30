# Observatório · rodada 019

Tema do refoco: agentes e multiagentes
Gerado em: 2026-12-29 23:41:34 (Brasília)

## Sinal
- Acurácia de decisão do credibility gate do CAUSA: 94,3% de decisões corretas com taxa de falso-prosseguir de 1,0%, elevando a acurácia geral de 52,5% para 90,5% em 628 datasets rotulados
- Fonte: https://arxiv.org/abs/2612.45560 — trecho conferido pelo código: "the gate decides correctly 94.3% of the time with a 1.0% false-proceed rate"

## Consistência
Consistente: perturbações de hiperparâmetros alteram no máximo 6% das decisões e as decisões são idênticas em três backbones de LLM diferentes

## Ponte para o Brasil
Adoção no Brasil depende de dados rotulados em português e infraestrutura local de pesquisa; o sinal é acadêmico e não há código público do CAUSA para validar.

## Quem paga
- Quem paga: analistas de dados em consultorias brasileiras de avaliação de impacto e políticas públicas
- Por que pagaria (hipótese): precisam decidir com segurança se os dados permitem estimar impacto causal antes de entregar relatório ao cliente
- Alternativa paga: ChatGPT Plus ou Claude Pro usados como assistente de análise
- Preço publicado: ChatGPT Plus: R$ 99,90 por mês
- Fonte: https://gruponinja.com.br/blog/quanto-custa-um-agente-de-ia — trecho conferido pelo código: "ChatGPT Plus: R$ 99,90 por mês, segundo a ."

## Peça aberta para teste local
- Peça técnica: open-multi-agent/open-multi-agent (https://github.com/open-multi-agent/open-multi-agent)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-24, 7207 estrelas

## Contraprova
Não há evidência de uso de credibility gate em análises causais no Brasil; pesquisadores locais costumam usar pacotes estatísticos tradicionais em R ou Python.

## Direção
DESCARTADO para teste local

- Pergunta verificável: É possível replicar o credibility gate do CAUSA com dados de programas sociais municipais brasileiros em hardware local sem API paga?
- Próximo passo verificável: Rodar o demo local do open-multi-agent sem chave de API e verificar se o runtime conclui offline; critério de conclusão: demo finaliza sem erro em máquina local.

Feito: rodada 019 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Rodar o demo local do open-multi-agent sem chave de API e verificar se o runtime conclui offline; critério de conclusão: demo finaliza sem erro em máquina local.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.45560 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.43098 (arXiv, 2026-12-27)
- https://arxiv.org/abs/2612.41898 (arXiv, 2026-12-25)
- https://arxiv.org/abs/2612.41467 (arXiv, 2026-12-24)
- https://gruponinja.com.br/blog/quanto-custa-um-agente-de-ia (Página web, sem data)
- https://algoritmodiario.com/quanto-custa-agente-de-ia-2026 (Página web, sem data)
- https://github.com/open-multi-agent/open-multi-agent (GitHub, 2026-12-24)
- https://github.com/LazyAGI/LazyLLM (GitHub, 2026-12-21)
