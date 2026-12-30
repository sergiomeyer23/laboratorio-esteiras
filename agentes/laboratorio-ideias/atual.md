# Resumo do Laboratório de Ideias

Rodadas cobertas: até 021
Atualizado em: 2026-12-29 23:39:58 (Brasília)

## Última rodada (021): transcrição e ditado em português com modelos abertos

Proposta: Ferramenta de transcrição privada em português para advogados brasileiros, sem envio de áudio para nuvem.

### Problema
- Problema: Advogados brasileiros precisam transcrever audiências e depoimentos para petições, mas serviços pagos enviam áudio para servidores externos, violando sigilo profissional.
- Fonte: https://github.com/zackees/transcribe-anything — trecho conferido pelo código: "Input a local file or url and this service will transcribe it using Whisper AI."

### Quem paga
- Quem paga: Advogados brasileiros que transcrevem audiências e depoimentos para petições
- Por que pagaria (hipótese): Precisam manter o áudio local para não violar o sigilo profissional ao enviar gravações para servidores externos, e economizam frente ao custo humano jurídico.
- Alternativa paga: VozParaTexto (transcrição por IA) ou transcritores humanos jurídicos/forenses
- Preço publicado: R$ 0,075 por minuto em planos (IA); R$ 8,00 a R$ 12,00 por minuto (humano jurídico/forense)
- Fonte: https://www.vozparatexto.com.br/blog/quanto-custa-uma-transcricao-de-audio-em-2026-guia-completo-de-precos-e-modelos — trecho conferido pelo código: "com valores partindo de apenas R$ 0,075 por minuto em planos"

### Vantagem
- Alternativa simples: Hoje advogados enviam áudio de audiências e depoimentos para serviços pagos de transcrição em nuvem ou contratam transcritores humanos, expondo o sigilo profissional.
- Vantagem concreta: A transcrição roda localmente com Whisper, sem envio de áudio para servidores externos, e gera speaker.json que particiona a conversa por quem está falando.
- Maior risco: Em computador comum sem GPU a transcrição pode ser lenta, e a instalação exige backends isolados com dependências próprias.

### Viabilidade
- Peça técnica: zackees/transcribe-anything (https://github.com/zackees/transcribe-anything)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-10-26, 1494 estrelas
- Execução: local
- Requisitos: Python; backends Whisper isolados por ambiente; GPU opcional (CUDA/Intel Arc/Mac-arm); CPU suportada; entrada arquivo local ou URL
- Menor versão para uma pessoa: CLI local que transcreve arquivo de áudio com Whisper em ambiente isolado, gerando speaker.json com diarização por falante
- Prazo (estimativa): 3 semana(s)

### Experimento
- Entrada: 10 arquivos de áudio públicos em português brasileiro (ex.: trechos do Common Voice PT-BR) com transcrições de referência e rótulos de falante, totalizando 30 minutos
- Saída esperada: transcrição em texto com speaker.json particionando falas por falante, gerada localmente sem envio de áudio à nuvem
- Métrica: WER (word error rate) em português e acurácia de diarização (falante correto por segmento)
- Meta de sucesso: WER <= 15% e acurácia de diarização >= 85% em comparação com a transcrição de referência
- Limite de reprovação: WER > 30% ou acurácia de diarização < 60% reprova a proposta

### Decisão
Decisão: SEGUIR

- Motivo: Nicho concreto de advogados brasileiros com dor documentada de sigilo profissional, preço público de concorrentes (R$0,075/min IA; R$8-12/min humano) e execução local viável com Whisper.
- Próximo passo verificável: Rodar Whisper large-v3 em 3 arquivos PT-BR do Common Voice, medir WER contra referência; prosseguir apenas se WER <= 15%.

## Ranking

Licença conferida na API do GitHub antes da análise. Ideia sem licença declarada fica fora do ranking.

| Posição | Ideia | Nota | Licença | Quem paga | Semanas | Maior risco | Rodada |
|---|---|---|---|---|---|---|---|
| 1 | aakashnath/InvoiceGuard-AI | 9 | MIT | Empresa (PME/Contábil) | 2 | Alto custo de softwares proprietários | 012 |
| 2 | talonicdev/talonic-python | 9 | MIT | Empresa (PME/Contábil) | 2 | Dependência de API keys de concorrentes | 012 |
| 3 | zackees/transcribe-anything | 9 | MIT | Advogados brasileiros que transcrevem audiências e depoimentos para petições | 3 | Em computador comum sem GPU a transcrição pode ser lenta, e a instalação exige backends isolados com dependências próprias. | 021 |
| 4 | vinta/hal-9000 | 8 | MIT | Escritórios de contabilidade e advocacia (consultoria de documentos) | não apurado | alucinações de contexto em consultas jurídicas sem ajuste fino | 002 |
| 5 | ainova-systems/operator-autopilot | 8 | MIT | Empreendedores e gestoras de PMEs (automação de tarefas) | não apurado | falhas silenciosas em automação crítica sem feedback humano | 002 |
| 6 | RavioleLabs/invoice-fixtures | 8 | MIT | Desenvolvedores/startups de IA | 2 | Dados sintéticos podem não replicar 100% a complexidade do padrão fiscal brasileiro (códigos de barra, Sefaz). | 004 |
| 7 | tinyasr | 8 | GPL-3.0 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4 | 005 |
| 8 | nampara-ai/librarian | 8 | MIT | PMEs varejistas e escritórios contábeis que acumulam PDFs | 6 semanas | Dependência de qualidade do texto de entrada | 007 |
| 9 | unified-kg-rag-on-aws | 8 | Apache-2.0 | empresa (escritório de advocacia/contabilidade) | 2 | necessidade de atualização manual do índice | 009 |
| 10 | dreamshiftdev/dreamshift | 8 | MIT | Escritórios de contabilidade e PMEs (adoção comunitária) | incerta | mercado saturado de automação | 010 |
| 11 | Macenajp/Security-Log-Analyzer | 8 | MIT | PMEs e escritórios de contabilidade (serviço de segurança e auditoria) | 6 | Necessidade de conhecimento técnico para configuração de logs em ambientes brasileiros diversificados | 011 |
| 12 | analyticTalesmith/invoice-ocr-llm-finetune | 8 | MIT | Desenvolvedor (Indie/Estúdio) | 4 | Complexidade de finetuning e falta de pesos | 012 |
| 13 | lektohq/lekto | 8 | GPL-3.0 | empresas de médio/grande porte que exigem compliance e auto-hospedagem | 4 | curva de implantação exige conhecimento técnico interno | 015 |
| 14 | metadist/synaplan | 8 | Apache-2.0 | PME que quer canal próprio no WhatsApp sem taxa mensal | 5 | Orquestração de contexto consistente across WhatsApp e e-mail usando modelos locais; risco de vazamento de dados sensíveis | 017 |
| 15 | habanada/BadgerPilot | 8 | MIT | empresa/ferramenta de dev | 8 | configuração complexa de pipelines | 018 |
| 16 | clanker-mind | 8 | MIT | PMEs que buscam automações simples sem custos de API | 0 | risco médio de hardware insuficiente para ajustes finos extensivos | 019 |
| 17 | openamer/openamer | 7 | Apache-2.0 | Pequenos varejos (análise de vendas/estoque) | não apurado | performance de queries vetoriais em hardware de entrada sob carga | 002 |
| 18 | patrick-john02/Document-Intelligence-MCP | 7 | MIT | Desenvolvedores de sistemas de PDV e empresas que digitalizam notas fiscais | 4 semanas | Precisão de OCR em documentos fiscais brasileiros | 007 |
| 19 | sentinel-rag | 7 | MIT | empresa (multinacional/grandes firmas) | 3 | complexidade de sincronização de políticas | 009 |
| 20 | mstieblov/oxium | 7 | Apache-2.0 | Desenvolvedores e startups (Android de entrada) | não informado | estabilidade de agentes em dispositivos variados | 010 |
