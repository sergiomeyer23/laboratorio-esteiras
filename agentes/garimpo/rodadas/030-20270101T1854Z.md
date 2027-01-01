# Garimpo · rodada 030

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2027-01-01 15:54:13 (Brasília)

Descoberta: Parsec é um runtime de agente que usa um curador aprendido para remover contexto pouco útil, reduzindo custo e tempo de execução; serve para estudar otimização de agentes com SLMs rodando localmente.

## Problema
- Problema: Desenvolvedores brasileiros que usam agentes de código pagando por token sofrem com o acúmulo de contexto a cada turno, o que eleva custo e latência das tarefas.
- Fonte: https://github.com/daseinlabs/parsec — trecho conferido pelo código: "Everything runs on your machine with your own credentials."

## Quem paga
- Quem paga: desenvolvedores e times de produto de startups brasileiras que rodam agentes de código com APIs pagas por token
- Por que pagaria (hipótese): para reduzir o acúmulo de contexto por turno e o custo por tarefa, já que o Parsec mede -39% no custo total
- Alternativa paga: Kimi K3.1 Pro, API paga por token usada como modelo principal
- Preço publicado: Entrada $2.00 / MTok Saída $10.00 / MTok
- Fonte: https://platform.kimi.ai/pt-br — trecho conferido pelo código: "Entrada $2.00 / MTok Saída $10.00 / MTok"

## Vantagem
- Alternativa simples: Hoje o agente acumula leituras de arquivos, resultados de busca, saídas de ferramentas e raciocínio a cada turno, sem filtrar contexto antes de enviar ao modelo.
- Vantagem concreta: O curador aprendido pontua e remove chunks pouco úteis, mantendo o conteúdo preservado byte-exact, com resultados medidos de −39% no custo, −25% no tempo e 62/100 tarefas resolvidas contra 57/100 sem compressão.
- Maior risco: A adoção exige instalar o binário Rust e depende de componentes fechados de treino/conta; por padrão o curador envia texto de chunks limitado a 2000 caracteres, a menos que se use um host próprio, e o experimento foi feito com modelo fixo Claude Sonnet 4.6.

## Viabilidade
- Peça técnica: daseinlabs/parsec (https://github.com/daseinlabs/parsec)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-28, 148 estrelas
- Execução: misto
- Requisitos: Rust 1.98; instaladores para macOS, Windows e Linux; plugin Claude Code; login via navegador; brain self-host opcional.
- Menor versão para uma pessoa: Instala o binário parsec e o plugin Claude Code para comprimir contexto localmente, podendo usar scoring externo ou um brain self-hosted.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 20 tarefas públicas do SWE-bench Verified com repositórios e testes oficiais, executadas duas vezes cada (com e sem compressão), sem dados reais de clientes
- Saída esperada: número de tarefas resolvidas pelo agente em cada braço e tempo de execução por tarefa
- Métrica: taxa de tarefas resolvidas (pass@1) e tempo médio por tarefa, comparando com e sem a camada de compressão
- Meta de sucesso: braço com compressão resolve pelo menos 5 tarefas a mais por 100 e reduz tempo médio em pelo menos 20% em relação ao braço sem compressão
- Limite de reprovação: braço com compressão resolve menos tarefas ou reduz tempo em menos de 10%, reprova a proposta

## Decisão
Decisão: APTO

- Motivo: A proposta tem métrica, meta realista e experimento controlado com tarefas públicas, embora haja dependência de componentes externos de treino/conta.
- Próximo passo verificável: Instalar o binário parsec e executar as 20 tarefas públicas do SWE-bench Verified duas vezes cada, com e sem compressão, registrando pass@1 e tempo médio; concluir se atingir pelo menos 5 tarefas a mais por 100 e redução de pelo menos 20% no tempo.

Feito: rodada 030 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Instalar o binário parsec e executar as 20 tarefas públicas do SWE-bench Verified duas vezes cada, com e sem compressão, registrando pass@1 e tempo médio; concluir se atingir pelo menos 5 tarefas a mais por 100 e redução de pelo menos 20% no tempo.

## Páginas abertas nesta rodada
- https://github.com/jrz97619761/test-model-thing (GitHub, 2027-01-01)
- https://github.com/FairyFali/SLMs-Survey (GitHub, 2026-12-24)
- https://github.com/daseinlabs/parsec (GitHub, 2026-12-28)
- https://github.com/kyegomez/PALI3 (GitHub, 2026-10-26)
- https://platform.kimi.ai/pt-br (Página web, sem data)
