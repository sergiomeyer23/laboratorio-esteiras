# Observatório · rodada 022

Tema do refoco: agentes e multiagentes
Gerado em: 2026-12-30 18:25:28 (Brasília)

## Sinal
- Em 50 tarefas complexas de planejamento, a colaboração conjunta elevou a taxa de satisfação de restrições de 40,7% para 73,3%, um ganho de 32,56 pontos percentuais.
- Fonte: https://arxiv.org/abs/2612.46302 — trecho conferido pelo código: "joint collaboration achieves a constraint satisfaction rate of 73.3% versus 40.7%"

## Consistência
O sinal é pontual no benchmark CLM e mais explicado pela coordenação por hipergrafo dependência-aware do que por colaboração em pares.

## Ponte para o Brasil
O sinal exige coordenação entre agentes com restrições acopladas; no Brasil, isso se encaixa em obrigações acessórias (SPED/eSocial/DCTFWeb) de escritórios de contabilidade, onde prazos, regras fiscais e dados de folha interagem. A adoção depende de modelos com bom PT-BR e execução local (Ollama/vLLM), já suportada pelos runtimes open-source citados, sem exigir API paga.

## Quem paga
- Quem paga: PMEs brasileiras com 200+ atendimentos por mês via WhatsApp
- Por que pagaria (hipótese): essas empresas já contratam agentes de WhatsApp com IA para triagem e atendimento, pagando mensalidade recorrente de operação
- Alternativa paga: Agente de WhatsApp com IA (plataforma semipronta + modelo de linguagem + integrações comuns)
- Preço publicado: R$ 800 – R$ 2.500 de operação mensal (implementação R$ 8.000 – R$ 25.000)
- Fonte: https://algoritmodiario.com/quanto-custa-agente-de-ia-2026 — trecho conferido pelo código: "Agente de WhatsApp com IA Plataforma semipronta + modelo de linguagem"

## Peça aberta para teste local
- Peça técnica: open-multi-agent/open-multi-agent (https://github.com/open-multi-agent/open-multi-agent)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-24, 7209 estrelas

## Contraprova
Já existem ERPs contábeis no Brasil (Conta Azul, Omie, Domínio) que automatizam partes isoladas, mas não há benchmark publicado de coordenação multiagente com restrições acopladas em tarefas contábeis brasileiras; a evidência do ganho de 32,56 pp vem apenas de 50 tarefas genéricas de planejamento em inglês.

## Direção
APTO para teste local

- Pergunta verificável: Em 10 tarefas de reconciliação SPED/eSocial de um escritório contábil, o runtime open-multi-agent com protocolo de equipe atinge pelo menos 60% de satisfação de restrições acopladas, versus baseline sequencial pareado?
- Próximo passo verificável: Clonar o repositório open-multi-agent (MIT), executar o demo determinístico local (sem API key) para validar o scheduler, e então montar um benchmark de 10 tarefas contábeis reais com rubrica de restrições; conclusão quando o relatório de runs offline mostrar a taxa medida para os dois braços.

Feito: rodada 022 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Clonar o repositório open-multi-agent (MIT), executar o demo determinístico local (sem API key) para validar o scheduler, e então montar um benchmark de 10 tarefas contábeis reais com rubrica de restrições; conclusão quando o relatório de runs offline mostrar a taxa medida para os dois braços.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.46302 (arXiv, 2026-12-29)
- https://arxiv.org/abs/2612.43098 (arXiv, 2026-12-27)
- https://arxiv.org/abs/2612.41898 (arXiv, 2026-12-25)
- https://arxiv.org/abs/2612.41467 (arXiv, 2026-12-24)
- https://gruponinja.com.br/blog/quanto-custa-um-agente-de-ia (Página web, sem data)
- https://algoritmodiario.com/quanto-custa-agente-de-ia-2026 (Página web, sem data)
- https://github.com/open-multi-agent/open-multi-agent (GitHub, 2026-12-24)
- https://github.com/LazyAGI/LazyLLM (GitHub, 2026-12-21)
