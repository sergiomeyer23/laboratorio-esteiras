# Garimpo · rodada 021

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2026-12-30 00:34:50 (Brasília)

Descoberta: O repositório oferece modelos pequenos (2.6 a 15.5 MB) para detectar e mascarar PII em 54 idiomas, executando localmente no navegador ou dispositivo, útil para estudar privacidade em pipelines de LLM.

## Problema
- Problema: Empresas brasileiras que usam APIs de LLM para atender clientes precisam evitar enviar CPF, nomes e endereços a provedores externos para cumprir a LGPD, e mascarar esses dados localmente reduz esse risco.
- Fonte: https://github.com/newmean-ai/pii — trecho conferido pelo código: "Mask PII before it reaches OpenAI, Anthropic or any LLM"

## Quem paga
- Quem paga: fintechs brasileiras que atendem clientes por chat usando APIs de LLM externas
- Por que pagaria (hipótese): para evitar enviar CPF, nomes e endereços a provedores externos e reduzir risco de conformidade com a LGPD
- Alternativa paga: APIs de IA do Google Cloud, como Gemini
- Preço publicado: US$ 300 em créditos para clientes novos
- Fonte: https://cloud.google.com/ai/apis?hl=pt-BR — trecho conferido pelo código: "Clientes novos ganham US$ 300 em créditos para executar, testar e implantar cargas de trabalho."

## Vantagem
- Alternativa simples: Hoje empresas enviam o texto do cliente diretamente para APIs de LLM externas sem mascaramento, ou usam serviços pagos de nuvem para detectar PII.
- Vantagem concreta: O repositório roda modelos de 2,6 a 15,5 MB localmente no navegador ou dispositivo e mascara nomes, e-mails, telefones, endereços e IDs antes do envio, mantendo o texto original no dispositivo.
- Maior risco: O modelo pode não capturar bem PII específico do Brasil como CPF, já que a camada de padrões (e-mail, URL, cartão, telefone) vem desligada por padrão e não há evidência de treinamento em dados brasileiros.

## Viabilidade
- Peça técnica: newmean-ai/pii (https://github.com/newmean-ai/pii)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2026-12-16, 221 estrelas
- Execução: local
- Requisitos: WebAssembly no navegador ou dispositivo; Python 3.9+, iOS 15+, Android 7.0+, Flutter ou Rust conforme plataforma; onnxruntime-web opcional, motor próprio de ~13 KB por padrão
- Menor versão para uma pessoa: O modelo nano de 2.6 MB detecta e mascara PII localmente via motor WebAssembly embutido, sem enviar texto a serviço externo
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 500 mensagens sintéticas em português com CPF, nome completo, e-mail e endereço brasileiro embutidos
- Saída esperada: texto mascarado com placeholders, sem CPF, nome, e-mail nem endereço originais
- Métrica: recall de campos PII sintéticos detectados antes do envio à API externa
- Meta de sucesso: recall >= 90% dos campos sintéticos detectados
- Limite de reprovação: recall < 75% dos campos sintéticos detectados

## Decisão
Decisão: APTO

- Motivo: O experimento já define métrica e meta verificáveis para o risco principal, que é a detecção de PII brasileiro.
- Próximo passo verificável: Gerar as 500 mensagens sintéticas em português com CPF, nome completo, e-mail e endereço e rodar a medição de recall do modelo local, concluindo quando o relatório de recall for obtido.

Feito: rodada 021 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Gerar as 500 mensagens sintéticas em português com CPF, nome completo, e-mail e endereço e rodar a medição de recall do modelo local, concluindo quando o relatório de recall for obtido.

## Páginas abertas nesta rodada
- https://github.com/jrz97619761/test-model-thing (GitHub, 2026-12-27)
- https://github.com/NandhaKishorM/vegaml (GitHub, 2026-12-25)
- https://github.com/FairyFali/SLMs-Survey (GitHub, 2026-12-24)
- https://github.com/newmean-ai/pii (GitHub, 2026-12-16)
- https://cloud.google.com/ai/apis?hl=pt-BR (Página web, sem data)
