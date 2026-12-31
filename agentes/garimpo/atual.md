# Garimpo · rodada 027

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2026-12-31 18:26:57 (Brasília)

Descoberta: vegaml produz decisões tipadas e calibradas a partir de um modelo de linguagem congelado mais um pequeno motor de física, com suporte a texto, imagem, áudio e vídeo, 73.728 tokens de contexto, e flags de abstain/unbound quando não deve decidir; serve para estudar como extrair respostas determinísticas e auditáveis de SLMs sem geração de texto, aplicável a triagem de documentos jurídicos.

## Problema
- Problema: Escritórios de advocacia imobiliária em São Paulo analisam contratos de locação manualmente para detectar cláusulas abusivas sob a Lei do Inquilinato (Lei 8.245/91), gastando horas por contrato e errando em casos limítrofes; um motor que lê o contrato inteiro de uma vez e devolve decisão calibrada com 'não decidir' reduz risco de erro e custo de revisão.
- Fonte: https://github.com/NandhaKishorM/vegaml — trecho conferido pelo código: "73,728 tokens of context. Whole contracts, threads and logs in one read."

## Quem paga
- Quem paga: Escritórios de advocacia imobiliária de pequeno e médio porte em São Paulo
- Por que pagaria (hipótese): Analisa contratos de locação manualmente para detectar cláusulas abusivas sob a Lei do Inquilinato (Lei 8.245/91), gastando horas por contrato e errando em casos limítrofes
- Alternativa paga: APIs de IA generativa do Google Cloud (Gemini) usadas hoje para processar textos jurídicos
- Preço publicado: US$ 300 em créditos para clientes novos
- Fonte: https://cloud.google.com/ai/apis?hl=pt-BR — trecho conferido pelo código: "Clientes novos ganham US$ 300 em créditos para executar, testar e implantar cargas de trabalho."

## Vantagem
- Alternativa simples: Advogados leem cada contrato de locação manualmente, cláusula por cláusula, para detectar abusividade sob a Lei 8.245/91, gastando horas por contrato e errando em casos limítrofes.
- Vantagem concreta: O motor lê o contrato inteiro numa única passagem (73.728 tokens) e devolve decisão tipada e calibrada com flag de abstain quando não deve decidir, sem gerar texto, rodando localmente sem custo de API paga.
- Maior risco: A calibração e as cabeças dependem de rótulos próprios do escritório e de um leitor congelado adequado ao português jurídico, com risco de desempenho ruim em casos fora da distribuição de treino.

## Viabilidade
- Peça técnica: NandhaKishorM/vegaml (https://github.com/NandhaKishorM/vegaml)
- Licença: Apache-2.0 (conferida na API do GitHub)
- Atividade: último envio em 2026-12-25, 331 estrelas
- Execução: local
- Requisitos: 6.4 GB de RAM, 8 threads de CPU (sem GPU) ou GPU com ~2 GB por bilhão de parâmetros do reader, além de um modelo reader congelado anexado; o motor de decisão de 14.3M roda localmente em CPU ou Apple Silicon (MPS).
- Menor versão para uma pessoa: A menor versão usa o motor de decisão de 14.3M com um reader congelado de 0.8B em CPU, lendo o contrato inteiro de uma vez e devolvendo decisão tipada com probabilidade calibrada e flags de abstain/unbound, sem gerar texto.
- Prazo (estimativa): 3 semana(s)

## Experimento
- Entrada: 100 contratos de locação sintéticos (50 com cláusula abusiva rotulada, 50 sem), cada um com até 70.000 tokens, incluindo 10 casos limítrofes rotulados como 'indecidível', gerados a partir de modelos públicos de contrato brasileiro
- Saída esperada: decisão tipada por contrato (abusiva / não abusiva / indecidível) com probabilidade calibrada e flags abstain/unbound, em JSON local, sem texto gerado
- Métrica: acurácia de classificação mais taxa de abstain correta nos 10 casos limítrofes
- Meta de sucesso: acurácia >= 85% e abstain >= 80% nos casos limítrofes, com tempo <= 5 s por contrato em CPU de 8 threads
- Limite de reprovação: acurácia < 70% ou abstain < 50% nos casos limítrofes, ou tempo > 30 s por contrato

## Decisão
Decisão: APTO

- Motivo: Nichos específicos (escritórios imobiliários em SP) com execução local, meta mensurável e alternativa paga (Gemini) identificada.
- Próximo passo verificável: Gerar 100 contratos sintéticos rotulados (50 abusivos, 50 não, 10 limítrofes) e executar o motor de 14.3M com reader 0.8B em CPU de 8 threads, concluindo quando o relatório JSON com acurácia, taxa de abstain e tempo por contrato for produzido.

Feito: rodada 027 de Garimpo
Pendente: executar o próximo passo.
Próxima tarefa: Gerar 100 contratos sintéticos rotulados (50 abusivos, 50 não, 10 limítrofes) e executar o motor de 14.3M com reader 0.8B em CPU de 8 threads, concluindo quando o relatório JSON com acurácia, taxa de abstain e tempo por contrato for produzido.

## Páginas abertas nesta rodada
- https://github.com/jrz97619761/test-model-thing (GitHub, 2026-12-31)
- https://github.com/NandhaKishorM/vegaml (GitHub, 2026-12-25)
- https://github.com/FairyFali/SLMs-Survey (GitHub, 2026-12-24)
- https://github.com/daseinlabs/parsec (GitHub, 2026-12-28)
- https://cloud.google.com/ai/apis?hl=pt-BR (Página web, sem data)
