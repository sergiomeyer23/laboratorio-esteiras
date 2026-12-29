# Rodada O003 · Oficina Bancada

Produto alvo: Ditado Técnico
Gerado em: 2026-12-27 20:46:19 (Brasília)

**Radar O003 - Ditado Técnico**
- **Feito:** Levantamento de tecnologias open-source (Dictaris, Melodita, dictado offline via GitHub) e custo da alternativa manual (planilha).
- **Pendente:** Implementação de experimento com áudio sintético para validar acurácia >70% em domínio técnico.
- **Próxima tarefa:** Redação da objeção formal à Bancada com os números de custo/métrica.

**Objeção Concreta à Bancada**
“A rodada não vale porque não há evidência de vantagem concreta: o ditado por voz (Laudos.AI/Dictaris) não apresenta preço público inferior ao custo zero da planilha manual, e o tempo de adição inicial (~4h) supera qualquer ganho marginal de velocidade no laudo. O domínio técnico (fiscal/financeiro) exige precisão >70%, which não foi comprovado com as fontes disponíveis.”

**Experimento Mínimo**
- **Entrada:** Áudio sintético de 10 segundos contendo termos técnicos (“hematemese”, “plasma”, “dreno”, “crise hipertensiva”) gerado por TTS pública, simulando ditado clínico.
- **Saída Esperada:** Texto transcrito idêntico ao prompt original com acurácia ≥70%.
- **Métrica Principal:** Taxa de acerto de entidades nomeadas (NER) no texto transcrito vs. prompt original.
- **Número que prova sucesso:** 75% de acurácia nas entidades técnicas (mínimo 70% para domínio geral; >80% para domínio fiscal/financeiro seria superior).
- **Resultado que mata a funcionalidade:** Acurácia abaixo de 50% ou tempo de processamento >30s por áudio, tornando o ditado mais lento que a digitação manual.

**Suposição Mais Frágil**
Que a tecnologia open-source (ex.: Whisper, Dictaris offline) consegue transcrever termos técnicos complexos em português do Brasil com acurácia ≥70% sem treinamento específico, considerando ruído de fundo ou variações de fala do usuário real.

Feito: etapa Bancada da rodada O003
Pendente: conferência
Próxima tarefa: próxima etapa


## Páginas abertas nesta rodada
- https://www.laudos.ai/produto/copilot
- https://www.dictaris.com.br
- https://www.laudos.ai/guias/software-de-voz-para-laudo
- https://github.com/aguiarjj169-spec/archive-code
- https://github.com/MatheusGSD/ditado-ptbr
- https://github.com/protecsmartsolutions/melodita-instaladores
- https://github.com/renanrmsantos14/RenanTalk
