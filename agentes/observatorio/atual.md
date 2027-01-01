# Observatório · rodada 030

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2027-01-01 18:44:20 (Brasília)

## Sinal
- SLMCoach reduz o footprint do LM-head em 99,2% e a memória de pico da GPU em 51,5%, mantendo fidelidade da resposta
- Fonte: https://arxiv.org/abs/2612.49216 — trecho conferido pelo código: "reduces the LM-head footprint by 99.2% and peak GPU memory by 51.5%"

## Consistência
sinal consistente no benchmark multi-turno; explicado pela reutilização cross-turn do cache, não por processamento isolado por consulta

## Ponte para o Brasil
O sinal se aplica a escritórios de contabilidade brasileiros que precisam de assistente de IA offline para responder consultas tributárias recorrentes sem enviar dados a APIs externas.

## Quem paga
- Quem paga: varejistas online brasileiros que operam chatbots de atendimento ao cliente via API de LLM
- Por que pagaria (hipótese): reduzir custo de API e memória de pico em inferência local de SLMs multi-turno
- Alternativa paga: APIs de IA generativa do Google Cloud (Gemini)
- Preço publicado: US$300 em créditos para clientes novos
- Fonte: https://cloud.google.com/ai/apis?hl=pt-BR — trecho conferido pelo código: "Client es novos ganham US$ 300 em créditos para executar, testar e implantar cargas de trabalho."

## Peça aberta para teste local
- Peça técnica: microsoft/PhiCookBook (https://github.com/microsoft/PhiCookBook)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-24, 3918 estrelas

## Contraprova
Não há evidência de adoção de SLMs com cache de LM-head em contabilidades brasileiras; a alternativa paga visível é Google Cloud (Gemini) com US$300 em créditos para clientes novos.

## Direção
APTO para teste local

- Pergunta verificável: Um notebook com CPU e 8 GB de RAM executa Phi-3-mini com inferência multi-turn mantendo latência abaixo de 5 s por resposta usando apenas cache local do LM-head?
- Próximo passo verificável: Clonar o PhiCookBook, rodar o exemplo de chat multi-turn em máquina local com CPU e medir memória de pico e tempo de resposta; conclusão se memória ficar abaixo de 4 GB e latência abaixo de 5 s.

Feito: rodada 030 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Clonar o PhiCookBook, rodar o exemplo de chat multi-turn em máquina local com CPU e medir memória de pico e tempo de resposta; conclusão se memória ficar abaixo de 4 GB e latência abaixo de 5 s.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.49677 (arXiv, 2026-12-31)
- https://arxiv.org/abs/2612.49664 (arXiv, 2026-12-31)
- https://arxiv.org/abs/2612.49216 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.49036 (arXiv, 2026-12-30)
- https://www.ibm.com/br-pt/think/insights/llm-apis (Página web, sem data)
- https://cloud.google.com/ai/apis?hl=pt-BR (Página web, sem data)
- https://github.com/microsoft/PhiCookBook (GitHub, 2026-12-24)
- https://github.com/breezedeus/Pix2Text (GitHub, 2026-08-23)
