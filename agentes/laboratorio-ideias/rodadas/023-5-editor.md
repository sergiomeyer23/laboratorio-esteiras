# Rodada 023 · Laboratório de Ideias

Tema: classificação de documentos em português com modelos abertos
Gerado em: 2026-12-30 15:26:28 (Brasília)
Candidatos descartados na triagem automática (licença ou relevância): 25

Proposta: Ferramenta local de análise de layout de PDF para classificar automaticamente páginas de processos administrativos em prefeituras brasileiras conforme o plano de classificação arquivística.

## Problema
- Problema: Servidores públicos de prefeituras brasileiras precisam classificar manualmente documentos digitalizados em PDF segundo o plano de classificação arquivística, exigência legal que consome tempo e gera erros de indexação.
- Fonte: https://github.com/huridocs/pdf-document-layout-analysis — trecho conferido pelo código: "segmentation and classification of different parts of PDF pages"

## Quem paga
- Quem paga: Prefeituras brasileiras que precisam cumprir exigência legal de classificação arquivística de documentos digitalizados
- Por que pagaria (hipótese): A classificação adequada de registros é exigência legal em órgãos públicos e impacta eficiência, segurança da informação e atendimento à população
- Alternativa paga: AgilDoc GED (serviço de gerenciamento eletrônico de documentos para pequenas empresas)
- Preço publicado: R$ 2.800,00 (GED BASIC) ou R$ 5.400,00 (GED PLUS)
- Fonte: https://agildoc.com.br/planos-de-gestao-documental/planos-de-ged-gerenciamento-eletronico-de-documentos — trecho conferido pelo código: "AGILDOC GED BASIC - GED + Armazenamento Digital de até 100.000 páginas"

## Vantagem
- Alternativa simples: Hoje servidores públicos leem cada página digitalizada e atribuem manualmente o código do plano de classificação arquivística, o que consome tempo e gera erros de indexação.
- Vantagem concreta: A ferramenta analisa localmente o layout das páginas (títulos, tabelas, texto) para sugerir a classe arquivística, reduzindo triagem manual sem depender de API paga, ao contrário do AgilDoc GED que é um serviço comercial.
- Maior risco: A maior risco é a precisão em documentos digitalizados de baixa qualidade e a adoção por servidores sem suporte técnico para operar Docker localmente.

## Viabilidade
- Peça técnica: huridocs/pdf-document-layout-analysis (https://github.com/huridocs/pdf-document-layout-analysis)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2026-10-29, 1371 estrelas
- Execução: local
- Requisitos: Docker (com suporte a GPU opcional), Tesseract OCR (150+ idiomas), Ollama para tradução opcional; interface Gradio e API REST incluídas no container
- Menor versão para uma pessoa: Implantar o container Docker, enviar PDFs via Gradio ou API REST para obter análise de layout, OCR e ordem de leitura, e aplicar regras do plano de classificação arquivística para rotular cada página
- Prazo (estimativa): 4 semana(s)

## Experimento
- Entrada: 50 PDFs sintéticos (5 por classe) gerados com layouts variados de títulos, tabelas e texto representando 10 classes do plano de classificação arquivística, com gabarito anotado
- Saída esperada: classe arquivística sugerida para cada página do PDF
- Métrica: acurácia de classificação de página em relação ao gabarito anotado
- Meta de sucesso: acurácia >= 80% das páginas classificadas corretamente
- Limite de reprovação: acurácia < 60% das páginas classificadas corretamente

## Decisão
Decisão: CONSERTAR

- Motivo: O preço publicado do AgilDoc GED não consta nas fontes fornecidas, então o campo de preço deve ser corrigido para 'não apurado' antes de validar a viabilidade comercial.
- Próximo passo verificável: Substituir o valor 'R$ 2.800,00 / R$ 5.400,00' por 'não apurado' na análise e verificar se existe fonte com preço publicado para a alternativa paga; se não houver, manter 'não apurado'.

Nota interna: 8/10

IDEIAS:
huridocs/pdf-document-layout-analysis | 8 | Prefeituras brasileiras que precisam cumprir exigência legal de classificação arquivística de documentos digitalizados | 4 | A maior risco é a precisão em documentos digitalizados de baixa qualidade e a adoção por servidores sem suporte técnico para operar Docker localmente.

Feito: análise de huridocs/pdf-document-layout-analysis
Pendente: executar o próximo passo.
Próxima tarefa: Substituir o valor 'R$ 2.800,00 / R$ 5.400,00' por 'não apurado' na análise e verificar se existe fonte com preço publicado para a alternativa paga; se não houver, manter 'não apurado'.

## Páginas abertas nesta rodada
- https://github.com/huridocs/pdf-document-layout-analysis (GitHub, 2026-10-29)
- https://github.com/lynote-ai/ai-text-detector (GitHub, 2026-12-18)
- https://github.com/HUST-SLOW/MuSc-V2 (GitHub, 2026-05-14)
- https://github.com/marieai/marie-ai (GitHub, 2026-12-30)
- https://agildoc.com.br/planos-de-gestao-documental/planos-de-ged-gerenciamento-eletronico-de-documentos (Página web, sem data)
- https://blog.1doc.com.br/plano-de-classificacao (Página web, sem data)
- https://www12.senado.leg.br/institucional/arquivo/instrumentos/plano-de-classificacao-e-tabela-de-temporalidade (Página web, sem data)
