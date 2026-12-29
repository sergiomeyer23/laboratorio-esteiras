# Laboratório de esteiras

> **Ativação pendente.** Para ligar o agendamento, crie o arquivo `.github/workflows/esteiras.yml` com o conteúdo de [codigo/esteiras.workflow.yml](codigo/esteiras.workflow.yml).

Esteiras de pesquisa pública que rodam sozinhas no GitHub Actions usando o FreeAI, com um juiz (Gemini Neon) que avalia as entregas e orienta as próximas rodadas.

**Comece pelo [PAINEL.md](PAINEL.md)**: ele mostra o status de cada esteira e a última nota do juiz.

## Estrutura

```
PAINEL.md                  status geral, com links
agentes/<esteira>/
  README.md                missão, etapas, cadência, régua e últimos vereditos
  atual.md                 resumo atual
  diretriz.md              diretriz vigente do juiz
  rodadas/                 todas as entregas
  descartes/               testes iniciais descartados (quando houver)
juiz/
  regras.md                régua fixa do juiz
  placar.md                placar dos julgamentos
  vereditos/               um arquivo por julgamento
  injecoes/                última diretriz injetada no prompt de cada esteira
  estado.json              controle de reprovações e pausas
estado/                    memória interna das esteiras (contadores, fontes vistas, fila do juiz)
codigo/                    runner, juiz, painel e sincronização
.github/workflows/         agendamento no GitHub Actions
```

## Esteiras

| Esteira | O que produz |
|---|---|
| [Laboratório de Ideias](agentes/laboratorio-ideias/) | ideias de produto de IA para uma pessoa sozinha no Brasil |
| [Lab Dores BR](agentes/lab-dores-br/) | dores pagas de pequenos negócios brasileiros |
| [Oficina de IA](agentes/oficina-ia/) | uma funcionalidade testável para um dos 5 produtos |
| [Árbitro de IA](agentes/arbitro-ia/) | duelos entre Laboratório e Oficina |
| [Universidade IA](agentes/universidade-ia/) | artigos científicos traduzidos em prática |
| [Observatório](agentes/observatorio/) | sinais e tendências aplicáveis ao Brasil |
| [Garimpo](agentes/garimpo/) | repositórios públicos pouco visíveis |

## Agenda e consumo

Os ciclos rodam todos os dias às 08h17, 12h17, 16h17 e 20h17 (Brasília). O Lab Dores BR roda só às 08h17 e 16h17. O GitHub pode atrasar alguns minutos.

Tempo médio medido por execução: Laboratório 146 s, Oficina 39 s, Árbitro 30 s, Garimpo 22 s, Dores 21 s, Observatório 18 s, Universidade 12 s. Um ciclo completo leva cerca de 5 minutos, ou 7 minutos num cenário lento.

| Cenário | Por ciclo | Por mês (124 ciclos) |
|---|---|---|
| Típico | 6 min | 744 min |
| Lento | 8 min | 992 min |

A cota considerada é de 2.000 min/mês. O runner para de iniciar ciclos ao chegar a 1.400 minutos estimados no mês. Para rodar fora de hora, use Actions → Esteiras do Laboratório → Run workflow.

## Como o juiz participa

1. O Actions executa as esteiras usando `agentes/<esteira>/diretriz.md` no prompt e coloca cada entrega nova em `estado/fila-juiz.json`.
2. O juiz roda fora do Actions, numa máquina com o Gemini Neon disponível. A cada 10 minutos ele busca novidades, julga a fila e envia vereditos e diretrizes.
3. O ciclo seguinte do Actions já usa as diretrizes novas.

Duas reprovações seguidas obrigam troca de tema ou estratégia. Três pausam a esteira. Para retomar, edite o `diretriz.md` dela.

Se o juiz estiver desligado, as esteiras continuam produzindo com a última diretriz e as entregas esperam na fila.
