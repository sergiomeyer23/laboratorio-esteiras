# Resumo da Oficina de IA

Última rodada examinada: 017
Atualizado em: 2026-12-30 15:27:07 (Brasília)

Rodada O017
Produto alvo: Validador Fiscal NF-e/NFS-e

Funcionalidade proposta: Validação offline em lote de XML de NF-e/NFS-e contra regras de IBS/CBS da Reforma 2026 usando as tabelas offline do servidor MCP fiscal brasileiro, retornando status por nota sem chamada externa.

## Problema
- Problema: Contadores de escritórios contábeis recebem lotes de XML de NF-e/NFS-e de clientes e precisam checar conformidade com IBS/CBS antes de escriturar, mas soluções pagas exigem cadastro/API e envio de dados para terceiros.
- Fonte: https://github.com/DeHor-Labs/mcp-fiscal-brasil — trecho conferido pelo código: "O único servidor MCP com suporte nativo a NF-e, NFS-e, SPED, eSocial, Simples Nacional e Reforma Tributária 2026 (IBS/CBS) - sem conta, sem chave e sem configuração."

## Quem paga
- Quem paga: Escritórios contábeis que recebem lotes de XML de NF-e/NFS-e de clientes para checar conformidade com IBS/CBS antes de escriturar
- Por que pagaria (hipótese): Porque validação fiscal automatizada em lote contra NT 2025.002/LC 214/2025 evita rejeições da SEFAZ e autuações, dispensando checagem nota a nota
- Alternativa paga: TribControl (validação fiscal de NF-e em lote) e Systax (validação tributária de NF-e)
- Preço publicado: não apurado
- Fonte: https://tribcontrol.com.br/funcionalidades/validacao-nfe — trecho conferido pelo código: "Envie os arquivos XML das suas NF-e e o TribControl valida todas as notas em lote contra a LC 214/2025"

## Vantagem
- Alternativa simples: Hoje o contador valida cada nota manualmente no portal da SEFAZ ou exporta para validadores pagos com cadastro e envio de XML para terceiros.
- Vantagem concreta: O script valida em lote offline usando as tabelas embutidas do mcp-fiscal-brasil, sem chave de API nem envio de dados, retornando status por nota.
- Maior risco: A principal limitação é depender da atualização das tabelas offline do repositório para acompanhar mudanças da Reforma 2026.

## Viabilidade
- Peça técnica: DeHor-Labs/mcp-fiscal-brasil (https://github.com/DeHor-Labs/mcp-fiscal-brasil)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-30, 481 estrelas
- Execução: local
- Requisitos: Python, uvx/uv e o pacote mcp-fiscal-brasil (tabelas offline embutidas; sem chave/API)
- Menor versão para uma pessoa: Script Python que executa o servidor MCP fiscal brasileiro localmente via uvx e chama a ferramenta offline de validação de NF-e/NFS-e com IBS/CBS em lote, retornando status por nota sem chamada externa.
- Prazo (estimativa): 2 semana(s)

## Experimento
- Entrada: 50 XML de NF-e sintéticos (30 conformes com IBS/CBS e 20 com erro de IBS/CBS), com gabarito por nota
- Saída esperada: status por nota (conforme/rejeitado) e código de rejeição quando aplicável
- Métrica: taxa de acerto da classificação em lote comparada ao gabarito
- Meta de sucesso: acerto >= 95% das 50 notas
- Limite de reprovação: acerto < 80% das 50 notas

## Decisão
Decisão: PENDENTE

- Motivo: A funcionalidade tem nicho concreto (escritórios contábeis), execução local sem API paga e experimento mensurável com meta de 95% de acerto. (Rebaixado pelo código: sem preço publicado que comprove gasto.)
- Próximo passo verificável: Implementar o script Python com uvx/mcp-fiscal-brasil, executar sobre os 50 XML sintéticos com gabarito e calcular a taxa de acerto; considerar aprovado se atingir 95%.

Feito: análise para Validador Fiscal NF-e/NFS-e
Pendente: executar o próximo passo.
Próxima tarefa: Implementar o script Python com uvx/mcp-fiscal-brasil, executar sobre os 50 XML sintéticos com gabarito e calcular a taxa de acerto; considerar aprovado se atingir 95%.

## Páginas abertas nesta rodada
- https://github.com/ZUGFeRD/mustangproject (GitHub, 2026-12-27)
- https://github.com/DeHor-Labs/mcp-fiscal-brasil (GitHub, 2026-12-30)
- https://github.com/jasy-pdf/jasy (GitHub, 2026-12-22)
- https://github.com/itplr-kosit/xrechnung-testsuite (GitHub, 2026-12-23)
- https://tribcontrol.com.br/funcionalidades/validacao-nfe (Página web, sem data)
- https://blog.xsoftware.com.br/xml-da-nota-fiscal-como-consultar-validar-e-importar (Página web, sem data)
- https://www.systax.com.br/validacao-tributaria-de-nf-e (Página web, sem data)
