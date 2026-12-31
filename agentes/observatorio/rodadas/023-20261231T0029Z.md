# Observatório · rodada 023

Tema do refoco: RAG local barato
Gerado em: 2026-12-30 21:29:42 (Brasília)

## Sinal
- A diferença de accuracy pode reverter de +14-16 pontos (Mem0) para +6-7 pontos (recuperação plana) quando os tokens usados para construir a memória são contabilizados
- Fonte: https://arxiv.org/abs/2612.43880 — trecho conferido pelo código: "At equal evidence tokens, Mem0's memories were 14 to 16 points more accurate than flat retrieval"

## Consistência
consistente no experimento auditado com 400 perguntas LoCoMo, explicado pela contagem de tokens e pelo rigor do juiz

## Ponte para o Brasil
Escritórios de advocacia de médio porte (10-50 advogados) no Brasil lidam com contratos e jurisprudência confidenciais sob a LGPD, têm laptops comuns sem GPU dedicada e precisam de busca offline; o português e a escala local tornam a indexação on-device viável, mas exigem validação da acurácia real.

## Quem paga
- Quem paga: escritórios brasileiros de advocacia ou contabilidade que precisam responder clientes com base em políticas e documentos internos
- Por que pagaria (hipótese): para ter um assistente que responde apenas a partir dos documentos cadastrados, com citação obrigatória e logs completos para operações sensíveis sob LGPD
- Alternativa paga: Ansora, chatbot de IA treinado nos documentos da empresa
- Preço publicado: Basic R$ 149 /mês; Pro R$ 349 /mês; Max R$ 699 /mês
- Fonte: https://ansora.com.br — trecho conferido pelo código: "Basic R$ 149 /mês Para começar com um chatbot e poucas páginas."

## Peça aberta para teste local
- Peça técnica: Marker-Inc-Korea/AutoRAG (https://github.com/Marker-Inc-Korea/AutoRAG)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2026-12-30, 6383 estrelas

## Contraprova
Já existe no Brasil o Ansora, chatbot de IA treinado nos documentos da empresa com planos publicados de R$ 149 a R$ 699 por mês; não há evidência publicada de adoção de RAG com memória (estilo Mem0) em escritórios brasileiros nem de medição de ganho de accuracy nesse nicho.

## Direção
APTO para teste local

- Pergunta verificável: Em 200 perguntas sobre contratos de um escritório brasileiro, a acurácia de flat retrieval iguala ou supera a de RAG com memória quando ambos recebem os mesmos tokens de evidência?
- Próximo passo verificável: Instalar o AutoRAG (licença Apache-2.0) em um laptop, indexar 50 contratos anonimizados de um escritório parceiro, criar 200 perguntas com chave de respostas revisada por um advogado, rodar flat retrieval versus memory com tokens equalizados e verificar se a diferença detectada é de ao menos 10 pontos em 97% das replicações.

Feito: rodada 023 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Instalar o AutoRAG (licença Apache-2.0) em um laptop, indexar 50 contratos anonimizados de um escritório parceiro, criar 200 perguntas com chave de respostas revisada por um advogado, rodar flat retrieval versus memory com tokens equalizados e verificar se a diferença detectada é de ao menos 10 pontos em 97% das replicações.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.43880 (arXiv, 2026-12-27)
- https://arxiv.org/abs/2612.42468 (arXiv, 2026-12-26)
- https://arxiv.org/abs/2612.39217 (arXiv, 2026-12-23)
- https://arxiv.org/abs/2612.38955 (arXiv, 2026-12-23)
- https://ansora.com.br (Página web, sem data)
- https://monochat.ai/pt/features/ai-knowledge-base (Página web, sem data)
- https://docsbot.ai/pt (Página web, sem data)
- https://github.com/Marker-Inc-Korea/AutoRAG (GitHub, 2026-12-30)
- https://github.com/u14app/neo-chat (GitHub, 2026-12-20)
