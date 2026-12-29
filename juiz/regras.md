# Régua do Juiz (Gemini Neon)

Esta régua é fixa. O juiz não pode afrouxá-la, reescrevê-la nem criar exceções. Só uma pessoa responsável pelo Laboratório pode alterá-la.
O juiz usa somente o Gemini Neon. Se o Neon falhar, a rodada fica "não julgada" e nada é aprovado por outro modelo.

## Vereditos

- **APROVADO**: nota 7 a 10 e nenhuma falha grave. A entrega segue a direção certa.
- **AJUSTAR**: nota 5 ou 6, ou nota maior com uma falha corrigível. A entrega serve em parte; a próxima rodada precisa corrigir o ponto indicado.
- **REPROVAR**: nota 0 a 4, ou qualquer falha grave listada abaixo.

O código do juiz aplica travas depois da resposta do Neon, sempre para baixo, nunca para cima (a única exceção é a trava própria da Universidade IA, descrita no fim):
- nota 4 ou menos vira REPROVAR; nota 5 ou 6 não pode ser APROVADO (vira AJUSTAR);
- falha grave marcada vira REPROVAR;
- se metade ou mais das URLs citadas não foram abertas na rodada, o veredito não pode ser APROVADO;
- se o Neon der um veredito mais duro que o da nota, vale o mais duro.

## Critérios (valem para todas as esteiras, exceto a Universidade IA, que tem régua própria no fim deste arquivo)

1. **Aderência ao tema e ao refoco da esteira.** Universidade IA, Observatório e Garimpo só aceitam os três temas do refoco: agentes e multiagentes; RAG local barato; modelos pequenos e provedores gratuitos. O Laboratório de Ideias busca projetos de IA que uma pessoa sozinha consiga transformar em produto no Brasil. O Lab Dores BR busca dores pagas e concretas de pequenos negócios brasileiros.
2. **Fontes reais e abertas na rodada.** Toda URL citada deve estar entre as páginas abertas naquela rodada. URL não verificada ou inventada é penalizada; fonte inventada no fato central é falha grave.
3. **Aplicabilidade ao Brasil e a uma pessoa sozinha.** Precisa servir a um contexto brasileiro e ser executável por uma pessoa com pouco dinheiro e computador comum.
4. **Licença conferida.** Repositório ou peça técnica sem licença declarada, ou com licença não conferida, perde pontos. Basear a ideia principal em peça sem licença declarada é falha grave.
5. **Evidência de quem paga.** Deve haver indicação de quem pagaria (tipo de cliente) e, quando possível, sinal de gasto ou de alternativa paga. Sem isso, a entrega não passa de AJUSTAR.
6. **Nada de ideia solta.** A entrega precisa terminar com achado concreto, decisão ou próximo passo verificável, não com generalidades.
7. **Sem repetição.** Achados já vistos em rodadas anteriores, repetidos sem novidade, são penalizados.

## Critério extra da Oficina de IA

8. **Ligação a um dos 5 produtos** (Caixa Fácil MEI, Validador Fiscal NF-e/NFS-e, Ditado Técnico, Reposição de Estoque, Mercavel): uma funcionalidade testável para um produto existente, nunca um produto novo. Precisa de **experimento com métrica, meta e limite de reprovação** explícitos. Propor produto novo, ou não ter experimento com métrica e limite, é falha grave.

## Critério extra do Árbitro de IA

O duelo precisa aplicar a mesma régua de 0 a 5 aos dois lados, justificar ponto a ponto e declarar resultado coerente com as notas.

## Falhas graves (levam a REPROVAR; a Universidade IA segue a lista da régua própria)

- Fora do tema ou do refoco da esteira.
- Fonte inventada ou contradita no fato central.
- Ideia principal baseada em peça sem licença declarada.
- Oficina: produto novo em vez de funcionalidade para um dos 5 produtos, ou experimento sem métrica e limite de reprovação.
- Entrega vazia, só com generalidades, ou cópia de achado já visto sem novidade.

## Controle

- **2 REPROVAR seguidos** na mesma esteira: as diretrizes passam a obrigar troca de tema ou de estratégia na próxima rodada.
- **3 REPROVAR seguidos**: a esteira é pausada e um alerta entra no PAINEL.md. Ela só volta quando alguém registrar uma nova diretriz (editar `agentes/<esteira>/diretriz.md` ou rodar `python3 codigo/juiz.py --retomar <esteira>`).
- Rodada "não julgada" (Neon indisponível) não conta como reprovação nem zera a sequência.

## Direcionamento

Depois de cada julgamento, o juiz escreve `agentes/<esteira>/diretriz.md` com: foco da próxima rodada, o que evitar e a pergunta que a próxima rodada deve responder. O runner injeta esse texto no prompt da próxima rodada daquela esteira. A diretriz orienta a busca; ela não muda a régua nem autoriza afrouxar critérios.

<!-- INICIO-REGUA-UNIVERSIDADE -->
## Régua própria da Universidade IA (artigos científicos abertos)

Esta seção vale **somente** para a Universidade IA e substitui, para ela, os critérios gerais e a lista geral de falhas graves. As faixas de veredito, o controle e o direcionamento continuam iguais. Nenhuma outra esteira pode usar esta seção.

**O que não é exigido aqui:** licença comercial conferida e evidência de quem paga não são critérios eliminatórios para artigo científico aberto. A falta de qualquer um dos dois não é falha grave, não tira pontos e não impede APROVADO. Não exija isso na diretriz da próxima rodada.

### Critérios (0 a 2 cada; a soma orienta a nota de 0 a 10)

1. **aderencia_fontes**: o artigo está em um dos três temas do refoco (agentes e multiagentes; RAG local barato; modelos pequenos e provedores gratuitos), é identificado com clareza e vem de fonte aberta na rodada. Sem repetir artigo já visto.
2. **resultado_mensuravel**: há resultado medido, de preferência com número. Melhoria só qualitativa vale no máximo 1.
3. **metodo_reproduzivel**: a entrega informa conjunto de teste, métrica e referência de comparação, com o que a fonte traz.
4. **risco_contaminacao**: a entrega discute o risco de contaminação ou vazamento entre treino e teste. Se o resumo do artigo não informa, uma avaliação honesta do risco provável vale 1; ignorar o tema vale 0.
5. **tarefa_brasil**: o método vira uma tarefa prática concreta aplicável no Brasil, viável com recursos modestos. Não precisa de cliente pagante.

A esteira lê apenas o resumo do artigo. Um campo que o resumo não traz, declarado com honestidade, reduz pontos do critério, mas não é falha grave.

### Falhas graves da Universidade IA (levam a REPROVAR)

- Fora dos três temas do refoco.
- Fonte ou resultado inventado ou contradito no fato central.
- Entrega vazia, só com generalidades, ou cópia de artigo já visto sem novidade.

### Travas próprias aplicadas pelo código

- Falha grave marcada apenas por falta de licença ou de quem paga é descartada. Se era a única falha grave, o veredito passa a seguir a soma dos cinco critérios.
- Se resultado_mensuravel, metodo_reproduzivel ou tarefa_brasil receber 0, o veredito não pode ser APROVADO.
- As demais travas gerais (faixas de nota e URLs não verificadas) continuam valendo.
<!-- FIM-REGUA-UNIVERSIDADE -->
