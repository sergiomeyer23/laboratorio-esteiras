# Garimpo · rodada 024

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2026-12-30 21:30:27 (Brasília)

Descoberta: O effGen transforma modelos pequenos de linguagem em agentes autônomos e permite estudo com backends locais e servidores compatíveis com OpenAI.

## Problema
- Problema: Pequenos escritórios contábeis no Brasil que precisam automatizar triagem de documentos fiscais sem enviar dados sensíveis para APIs pagas de LLM.
- Fonte: https://github.com/ctrl-gaurav/effGen — trecho conferido pelo código: "4 local backends · 66 built-in tools · 9 presets · 35 prompt templates · image / audio / video"

## Quem paga
- Quem paga: pequenos escritórios contábeis brasileiros que processam notas fiscais eletrônicas e precisam triar documentos sem expor dados de clientes a APIs externas
- Por que pagaria (hipótese): porque a triagem manual de documentos fiscais consome horas de contador e o uso de LLMs remotos pagos por token eleva o custo operacional e levanta preocupação de sigilo fiscal
- Alternativa paga: APIs de LLM remotos como OpenAI, Anthropic Claude ou Google Gemini citadas na fonte como provedores de chat completions pagos por token
- Preço publicado: não apurado (nenhum preço publicado nas fontes abertas)
- Fonte: https://icardb.com/artigos/api-de-llm-na-pratica — trecho conferido pelo código: "Ollama / Local Privacidade total, sem custo de API Requer GPU potente, modelos menores"

## Vantagem
- Alternativa simples: Hoje a triagem é feita manualmente por contador ou com scripts ad-hoc sem agente autônomo, recorrendo a APIs remotas pagas por token.
- Vantagem concreta: Permite rodar modelos pequenos localmente via backends como vLLM, Ollama ou LM Studio, mantendo dados fiscais sensíveis no escritório enquanto automatiza triagem com agentes e ferramentas.
- Maior risco: Modelos pequenos podem falhar em tool calling e exigir probe_tool_calling via effgen doctor, além de depender de hardware local; próximo passo verificável é rodar effgen doctor em um modelo local e medir response.termination em um lote de 50 notas fiscais.

## Viabilidade
- Peça técnica: ctrl-gaurav/effGen (https://github.com/ctrl-gaurav/effGen)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2026-10-01, 218 estrelas
- Execução: misto
- Requisitos: Python; pode usar 4 backends locais (Ollama, vLLM, LM Studio ou gateway compatível com OpenAI) ou provedores cloud pagos por token; inclui 66 ferramentas embutidas e presets
- Menor versão para uma pessoa: A menor versão cria um agente com um modelo pequeno servido localmente pelo Ollama e ferramentas embutidas do effGen para triar documentos fiscais
- Prazo (estimativa): 3 semana(s)

## Experimento
- Entrada: 100 notas fiscais eletrônicas sintéticas em XML (dados fictícios de CNPJ, valores e CFOP), com categorias de triagem conhecidas
- Saída esperada: categoria de triagem atribuída a cada documento (ex.: despesa operacional, receita de serviço, insumo)
- Métrica: taxa de acerto na triagem automática feita pelo agente local
- Meta de sucesso: acerto >= 90% em triagem correta sem chamadas a APIs pagas
- Limite de reprovação: acerto < 75% reprova a proposta para uso em escritório

## Decisão
Decisão: APTO

- Motivo: A proposta atende ao nicho de escritórios contábeis brasileiros ao permitir triagem local de documentos fiscais sensíveis e possui experimento mensurável para validar o ganho.
- Próximo passo verificável: Rodar effgen doctor em um modelo pequeno servido localmente e medir response.termination em 50 notas fiscais sintéticas, considerando concluído se a taxa de triagem correta for >= 90% sem chamadas a APIs pagas.

Feito: rodada 024 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Rodar effgen doctor em um modelo pequeno servido localmente e medir response.termination em 50 notas fiscais sintéticas, considerando concluído se a taxa de triagem correta for >= 90% sem chamadas a APIs pagas.

## Páginas abertas nesta rodada
- https://github.com/jrz97619761/test-model-thing (GitHub, 2026-12-27)
- https://github.com/NandhaKishorM/vegaml (GitHub, 2026-12-25)
- https://github.com/FairyFali/SLMs-Survey (GitHub, 2026-12-24)
- https://github.com/ctrl-gaurav/effGen (GitHub, 2026-10-01)
- https://icardb.com/artigos/api-de-llm-na-pratica (Página web, sem data)
