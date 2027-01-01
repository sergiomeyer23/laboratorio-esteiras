# Observatório · rodada 027

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2026-12-31 21:29:36 (Brasília)

## Sinal
- SLMs gratuitos/localmente geram dados sintéticos tabulares com 99.1% de amostras aceitas e utilidade downstream de 96.7% do score de dados reais sem DP (85.8% com epsilon=1), enquanto ataque de membership inference fica em AUC 0.48-0.51, próximo de aleatório.
- Fonte: https://arxiv.org/abs/2612.48084 — trecho conferido pelo código: "Downstream utility reaches 96.7% of the real-data score without DP and 85.8% at epsilon=1"

## Consistência
consistente: 180 configurações em 8 SLMs e 4 benchmarks, com rejeição schema-aware por construção; o sinal explica-se pela validação de esquema tipado e não pela escala do modelo, já que um LLM de 20B não superou os SLMs.

## Ponte para o Brasil
A adoção no Brasil depende de dados tabulares sensíveis, como cadastro e crédito, e de capacidade local; SLMs como Phi podem rodar localmente, mas o SAGE foi avaliado em benchmarks públicos não brasileiros.

## Quem paga
- Quem paga: Departamentos de ciência de dados de fintechs brasileiras sujeitas à LGPD
- Por que pagaria (hipótese): Precisam gerar dados sintéticos tabulares válidos para treinar modelos de risco sem expor registros sensíveis, reduzindo dependência de API paga.
- Alternativa paga: APIs de IA generativa do Google Cloud (Gemini) para tarefas de IA
- Preço publicado: US$300 em créditos para novos clientes
- Fonte: https://cloud.google.com/ai/apis?hl=pt-BR — trecho conferido pelo código: "Client novos ganham US$ 300 em créditos para executar, testar e implantar cargas de trabalho."

## Peça aberta para teste local
- Peça técnica: microsoft/PhiCookBook (https://github.com/microsoft/PhiCookBook)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-24, 3917 estrelas

## Contraprova
Não há evidência de uso do SAGE nem de métricas de utilidade e privacidade em bases brasileiras; a alternativa paga citada é o Google Cloud Gemini, com US$300 em créditos para novos clientes.

## Direção
DESCARTADO para teste local

- Pergunta verificável: Um SLM local gera tabela sintética de cadastro de crédito com 99,1% de amostras aceitas e utilidade downstream de pelo menos 85,8% do score de dados reais em uma base brasileira anonimizada?
- Próximo passo verificável: Rodar Phi localmente com o PhiCookBook para gerar dados sintéticos de uma base de cadastro brasileira anonimizada e medir aceitação por schema e utilidade downstream; conclusão se a utilidade atingir pelo menos 85,8%.

Feito: rodada 027 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Rodar Phi localmente com o PhiCookBook para gerar dados sintéticos de uma base de cadastro brasileira anonimizada e medir aceitação por schema e utilidade downstream; conclusão se a utilidade atingir pelo menos 85,8%.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.49036 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.48084 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.44518 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.33432 (arXiv, 2026-12-20)
- https://cloud.google.com/ai/apis?hl=pt-BR (Página web, sem data)
- https://github.com/microsoft/PhiCookBook (GitHub, 2026-12-24)
- https://github.com/breezedeus/Pix2Text (GitHub, 2026-08-23)
