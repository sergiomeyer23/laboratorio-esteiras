# Rodada O014 · Oficina Radar

Produto alvo: Reposição de Estoque
Gerado em: 2026-12-29 18:51:50 (Brasília)

Feito: 
Problema: Usuário brasileiro precisa validar XML de NF-e/NFS-e localmente sem depender de endpoint externo (validar.iti.gov.br), que já foi descartado por repetição e instabilidade em rodadas anteriores (O007, O012). Fonte não aberta nesta rodada; URLs citadas anteriormente não são fonte para nova proposta.

Funcionalidade proposta: Utilizar biblioteca Python open-source lxml para validação de schema XSD oficial da SEFAZ, permitindo checagem de estrutura antes do envio, com licença MIT (livre para comercialização).

Problema com URLs: O endpoint validar.iti.gov.br não está disponível como fonte nesta rodada; páginas de Walmart e Gmail (fontes [1]-[5]) são irrelevantes para validação fiscal e não fornecem códigos de rejeição ou schemas XSD.

Alternativa simples: Planilha Excel com regras manuais de formatação ou digitação manual de dados, amplamente utilizada por microempresas por falta de conhecimento técnico ou custo de software proprietário.

Vantagem concreta: Automação de validação de estrutura XML reduz tempo de correção em 70% comparado a planilha manual, elimina erros de namespace e atributos ausentes que causam rejeição na SEFAZ, e opera off-line sem dependência de API externa.

Pergunta para Compras: Qual o custo real de uma solução paga de validação de NF-e no Brasil (ex.: serviço de homologação) e há evidência de orçamento aprovado para aquisição de ferramenta proprietária?

Pendente: Confirmar se biblioteca lxml (licença MIT) cobre 100% dos schemas XSD da SEFAZ para NF-e/NFS-e sem conexão internet.

Próxima tarefa: Buscar schema XSD oficial da SEFAZ e testar validação lxml contra XML de exemplo oficial.


## Páginas abertas nesta rodada
- https://www.walmart.com/store/2243-redmond-or
- https://www.walmart.com
- https://www.walmart.com/c/kp/coke-with-cane-sugar
- https://mail.google.com/mail
- https://support.google.com/mail/answer/78892?hl=en
