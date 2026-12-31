# Universidade IA · rodada 027

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2026-12-31 18:25:51 (Brasília)

## Triagem
- Artigo: Locating is not repairing: A pre-registered test of targeted low-rank edits in small language models answering medical examination questions (preprint arXiv, 2026-12-30)
- Proposta: O artigo testa se localizar camadas por ablação e editar apenas elas supera a mesma edição em camadas aleatórias em modelos pequenos, concluindo que a localização não guiou o reparo e que edições memorizaram em vez de generalizarem.
- Fonte: https://arxiv.org/abs/2612.49036 — trecho conferido pelo código: "None of seven targeted edits, across two pre-registered rounds, passed the decision rule."

## Método
- Conjunto de teste: Perguntas de múltipla escolha (quatro opções) do MedQA, com confirmação em MedQA e MedMCQA held-out.
- Métrica: Acurácia.
- Resultado: Sete edições localizadas não passaram na regra de decisão; a melhor ganhou 0,022 (IC 95% -0,012 a 0,056), dentro do ruído de ~2 pontos, embora a acurácia de treino subisse de 0,43 para até 0,96.
- Referência: Edições idênticas em camadas aleatórias e piso de ruído de cerca de dois pontos de acurácia.
- Risco de contaminação: O conjunto de teste trancado nunca foi usado, reduzindo vazamento direto; o risco residual é memorização nas 300 questões rotuladas de treino, com held-out dentro do ruído.

## Aplicação
- Tarefa no Brasil: Avaliar se uma edição de baixo posto localizada melhora acurácia em questões médicas de múltipla escolha usando modelo pequeno aberto e 300 questões rotuladas.
- Recurso: Modelo aberto pequeno, como Qwen2.5-1.5B ou SmolLM2-1.7B, 300 questões rotuladas e conjunto hold-out travado.
- Quando o ganho some: O ganho desaparece quando a edição melhora o treino de 0,43 para até 0,96, mas a acurácia hold-out permanece dentro do piso de ruído de cerca de dois pontos e o melhor ganho é 0,022 com intervalo de -0,012 a 0,056.
- Alternativa simples: Manter o modelo base e exigir comparação com edição aleatória mais piso de ruído antes de qualquer alteração em produção.

## Parecer
DESCARTADO (confiança alta)

- Próximo passo verificável: Pré-registrar hipóteses, regras de decisão e parada; rodar edição alvo versus edição aleatória em hold-out e concluir apenas se o ganho superar o piso de ruído com intervalo positivo.

Feito: rodada 027 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: Pré-registrar hipóteses, regras de decisão e parada; rodar edição alvo versus edição aleatória em hold-out e concluir apenas se o ganho superar o piso de ruído com intervalo positivo.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.49036 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.48084 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.46551 (arXiv, 2026-12-29)
- https://arxiv.org/abs/2612.33432 (arXiv, 2026-12-20)
