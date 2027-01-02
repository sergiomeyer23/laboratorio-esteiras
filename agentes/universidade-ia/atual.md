# Universidade IA · rodada 033

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2027-01-02 00:32:48 (Brasília)

## Triagem
- Artigo: Models Need Degrees: Teaching a Small Medical Language Model a Job's Skills Before the Job (preprint arXiv, 2026-12-31)
- Proposta: Ensina cinco skills antes do job de classificar resultados de ensaios clínicos; em 2.088 questões travadas com 250 rótulos de médicos, alcança 89.5 macro F1 (ganho de 8.9 vs 80.6 sem lições; IC 95% 6.9–11.0); risco de contaminação porque um modelo maior escreveu os rótulos das lições, exceto p-values rotulados por código.
- Fonte: https://arxiv.org/abs/2612.49664 — trecho conferido pelo código: "lessons in five skills score 89.5 macro F1, against 80.6 with no first lessons"

## Método
- Conjunto de teste: 2.088 questões bloqueadas sobre resumos de ensaios clínicos, decidindo se o tratamento A fez o resultado subir, descer ou não mudar frente ao B
- Métrica: macro F1
- Resultado: Com 250 labels de médicos, lições em cinco habilidades pontuaram 89.5 macro F1; sem lições 80.6; fill-in-the-blank 82.0; praticar o trabalho 91.8; duas das cinco habilidades juntas dão a resposta do trabalho; outras três sozinhas 84.9; o modelo que praticou o trabalho pontuou 91.4 antes de ver qualquer label de médico, próximo dos 92.1 do modelo maior que rotulou as lições
- Referência: baseline sem lições prévias (80.6 macro F1) e fill-in-the-blank sobre o mesmo texto (82.0 macro F1)
- Risco de contaminação: O resumo não detalha protocolo anti-contaminação; risco provável moderado, pois um modelo maior gerou os labels (exceto p-values por código) e o estudo cobre um único modelo e uma única tarefa

## Aplicação
- Tarefa no Brasil: Classificar resumos de ensaios clínicos em português em três classes de direção do efeito (subiu, caiu, sem diferença clara), treinando primeiro habilidades do ofício em modelo pequeno.
- Recurso: Cerca de 250 rótulos de médicos, um modelo maior para rotular as lições de habilidades (exceto p-valores rotulados por código) e 2.088 questões bloqueadas para avaliação.
- Quando o ganho some: O ganho desaparece quando o modelo pratica o próprio ofício (91,8 vs 89,5 macro F1) e quando as habilidades não são as duas que compõem a resposta (84,9, ganho de 2,92 pontos não significativo).
- Alternativa simples: Treinar diretamente no ofício com rótulos de médicos, que atinge 91,8 macro F1 e 91,4 mesmo sem rótulos médicos.

## Parecer
APTO (confiança baixa)

- Próximo passo verificável: Reproduzir em 10 repetições com 2.088 questões bloqueadas e comparar contra treino direto no ofício; critério de conclusão: ganho superior a 3 pontos de macro F1.

Feito: rodada 033 de Universidade IA
Pendente: executar o próximo passo.
Próxima tarefa: Reproduzir em 10 repetições com 2.088 questões bloqueadas e comparar contra treino direto no ofício; critério de conclusão: ganho superior a 3 pontos de macro F1.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.49664 (arXiv, 2026-12-31)
- https://arxiv.org/abs/2612.49216 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.48084 (arXiv, 2026-12-30)
- https://arxiv.org/abs/2612.46551 (arXiv, 2026-12-29)
