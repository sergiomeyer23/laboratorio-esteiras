# Rodada 031 · Laboratório de Ideias

Tema: classificação de documentos em português com modelos abertos
Gerado em: 2027-01-01 21:41:43 (Brasília)
Candidatos descartados na triagem automática (licença ou relevância): 25

Proposta: Classificador local de documentos jurídicos em português para escritórios de advocacia brasileiros de pequeno porte, rodando em computador comum sem API paga.

## Problema
- Problema: Escritórios de advocacia brasileiros de pequeno porte recebem dezenas de petições, contratos e procurações por semana e perdem horas classificando manualmente por tipo de ação e cliente, atrasando prazos processuais.
- Fonte: https://github.com/marieai/marie-ai — trecho conferido pelo código: "Complex data extraction and orchestration framework designed for processing unstructured documents. It integrates AI-powered document pipelines (GenAI, LLM, VLLM) into your applications, supporting various tasks such as document cleanup, optical character recognition (OCR), classification, splitting, named entity recognition, and form processing"

## Quem paga
- Quem paga: escritórios de advocacia brasileiros de pequeno porte
- Por que pagaria (hipótese): precisam classificar petições, contratos e procurações rapidamente para cumprir prazos processuais
- Alternativa paga: Folderit, software de gestão eletrônica de documentos (GED)
- Preço publicado: não apurado (nenhum preço publicado nas fontes abertas)
- Fonte: https://www.folderit.com/pt-br — trecho conferido pelo código: "Software de gestão eletrônica de documentos (GED)"

## Vantagem
- Alternativa simples: Hoje o escritório classifica manualmente cada petição, contrato e procuração por tipo de ação e cliente, consumindo horas que atrasam prazos processuais.
- Vantagem concreta: O classificador local automatiza a triagem em português sem API paga, rodando no computador comum do escritório e liberando horas para prazos.
- Maior risco: A arquitetura agentic com DAGs e SLAs do Marie-AI pode exigir configuração e recursos além de um computador comum, dificultando a adoção por um solo desenvolvedor.

## Viabilidade
- Peça técnica: marieai/marie-ai (https://github.com/marieai/marie-ai)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-31, 98 estrelas
- Execução: misto
- Requisitos: Python; pipelines GenAI/LLM/VLLM; agentes para OCR, classificação, NER e transformação; orquestração por DAGs e jobs (hardware mínimo não documentado)
- Menor versão para uma pessoa: Menor versão: pipeline local de OCR e classificação de documentos jurídicos em português usando os agentes da Marie-AI orquestrados por DAGs, com LLM/VLLM possivelmente externo ou em GPU.
- Prazo (estimativa): 6 semana(s)

## Experimento
- Entrada: 200 documentos jurídicos em português sintéticos ou públicos (petições iniciais, contestações, recursos, procurações e contratos), sem dados reais de clientes
- Saída esperada: classe do tipo de ação e cliente associado para cada documento
- Métrica: acurácia de classificação por tipo de ação, ligada à redução de triagem manual
- Meta de sucesso: acerto >= 90% na classificação de tipo de ação em documentos do nicho
- Limite de reprovação: acerto < 75% na classificação de tipo de ação em documentos do nicho

## Decisão
Decisão: CONSERTAR

- Motivo: A arquitetura agentic com DAGs e LLM/VLLM do Marie-AI pode exigir recursos além de um computador comum, comprometendo a viabilidade para um solo desenvolvedor.
- Próximo passo verificável: Prototipar uma versão mínima com classificador de texto fine-tuned local (ex.: BERTimbau) sobre 200 documentos sintéticos e medir acurácia de tipo de ação antes de adotar a arquitetura agentic completa.

Nota interna: 7/10

IDEIAS:
marieai/marie-ai | 7 | escritórios de advocacia brasileiros de pequeno porte | 6 | A arquitetura agentic com DAGs e SLAs do Marie-AI pode exigir configuração e recursos além de um computador comum, dificultando a adoção por um solo desenvolvedor.

Feito: análise de marieai/marie-ai
Pendente: executar o próximo passo.
Próxima tarefa: Prototipar uma versão mínima com classificador de texto fine-tuned local (ex.: BERTimbau) sobre 200 documentos sintéticos e medir acurácia de tipo de ação antes de adotar a arquitetura agentic completa.

## Páginas abertas nesta rodada
- https://github.com/lynote-ai/ai-text-detector (GitHub, 2026-12-18)
- https://github.com/HUST-SLOW/MuSc-V2 (GitHub, 2026-05-14)
- https://github.com/marieai/marie-ai (GitHub, 2026-12-31)
- https://github.com/Emmimal/temporal-rag (GitHub, 2026-05-15)
- https://pactaclara.com.br/artigos/plano-de-classificacao-de-documentos (Página web, sem data)
- https://www12.senado.leg.br/institucional/arquivo/instrumentos/plano-de-classificacao-e-tabela-de-temporalidade (Página web, sem data)
- https://www.folderit.com/pt-br (Página web, sem data)
