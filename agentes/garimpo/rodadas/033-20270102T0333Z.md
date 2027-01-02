# Garimpo · rodada 033

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2027-01-02 00:33:56 (Brasília)

Descoberta: Framework MLX para experimentar e treinar arquiteturas alternativas de modelos de linguagem localmente, sem depender de API paga, servindo como base de estudo para protótipos próprios.

## Problema
- Problema: Escritórios de contabilidade em cidades do interior do Brasil precisam classificar e extrair dados de notas fiscais eletrônicas sem pagar por APIs comerciais, e não têm GPU dedicada.
- Fonte: https://github.com/jrz97619761/test-model-thing — trecho conferido pelo código: "A small work-in-progress language model framework for experimenting and training with various architectures, built with MLX."

## Quem paga
- Quem paga: escritórios de contabilidade em cidades do interior do Brasil
- Por que pagaria (hipótese): precisam classificar e extrair dados de notas fiscais eletrônicas sem pagar por APIs comerciais e sem GPU dedicada
- Alternativa paga: APIs comerciais de extração de NF-e (não citadas nas fontes)
- Preço publicado: não apurado (nenhum preço publicado nas fontes abertas)
- Fonte: https://github.com/jrz97619761/test-model-thing — trecho conferido pelo código: "A small work-in-progress language model framework for experimenting and training"

## Vantagem
- Alternativa simples: Hoje os escritórios fazem extração e classificação de NF-e manualmente ou com scripts básicos sem modelo treinado, pagando tempo de operador.
- Vantagem concreta: Permite experimentar e treinar arquiteturas alternativas de modelo localmente em CPU ou Apple Silicon, sem pagar API comercial, sobre dados próprios do escritório.
- Maior risco: Projeto em estágio muito inicial, com features faltando, documentação incompleta e sem suporte AMD, exigindo esforço próprio de adaptação.

## Viabilidade
- Peça técnica: jrz97619761/test-model-thing (https://github.com/jrz97619761/test-model-thing)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2027-01-01, 443 estrelas
- Execução: local
- Requisitos: Python, MLX; macOS (Apple Silicon) ou Linux/WSL (CUDA GPU ou CPU); AMD não suportado
- Menor versão para uma pessoa: A menor versão usa o bloco RNN de prova de conceito com BPE e o encoder/decoder base para treinar um modelo local de classificação/extracao de campos de NF-e
- Prazo (estimativa): 10 semana(s)

## Experimento
- Entrada: 500 notas fiscais eletrônicas sintéticas com campos chave-valor rotulados (número, data, CNPJ, valor total), geradas localmente em Python
- Saída esperada: modelo local treinado com o bloco RNN de prova de conceito e BPE, classificando/extraíndo os campos das NF-e de teste
- Métrica: acurácia de extração por campo nas NF-e de teste
- Meta de sucesso: acurácia >= 85% por campo em validação local
- Limite de reprovação: acurácia < 70% por campo em validação local

## Decisão
Decisão: APTO

- Motivo: O experimento local está bem definido com entrada, saída, métrica e meta mensurável, e existe caminho de execução em CPU sem API paga.
- Próximo passo verificável: Executar um smoke test em CPU com 50 NF-e sintéticas e registrar a acurácia por campo como linha de base antes da escala para 500.

Feito: rodada 033 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Executar um smoke test em CPU com 50 NF-e sintéticas e registrar a acurácia por campo como linha de base antes da escala para 500.

## Páginas abertas nesta rodada
- https://github.com/jrz97619761/test-model-thing (GitHub, 2027-01-01)
- https://github.com/FairyFali/SLMs-Survey (GitHub, 2026-12-24)
- https://github.com/kyegomez/PALI3 (GitHub, 2026-10-26)
- https://github.com/YoungZ365/SOD (GitHub, 2026-12-31)
