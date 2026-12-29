# Rodada O007 · Oficina Bancada

Produto alvo: Validador Fiscal NF-e/NFS-e
Gerado em: 2026-12-28 16:45:54 (Brasília)

Funcionalidade proposta: Script Python que loteia validação de XMLs NF-e/NFS-e contra endpoint https://validar.iti.gov.br, extraindo código de rejeição e mensagem de correção do JSON retornado.

Vantagem concreta: Automação em lote de arquivos XML armazenados localmente; eliminação de repetição manual; integração com pipeline de CI/CD para validação pré-emissora sem intervenção humana.

Implementação: Utilizar biblioteca `requests` para POST do conteúdo do XML; parser `json` para extrair `code` e `message` dos erros; laço `for` para processar múltiplos arquivos; saída em CSV com status, código e sugestão de correção. Peça técnica aberta: documentação da API no validadornf.com.br (Fonte [2]), que descreve parâmetros de entrada e estrutura do JSON de resposta sob licença de uso gratuito.

Experimento: Entrada sintética composta por 10 XMLs NF-e com códigos de rejeição conhecidos (ex.: 100 - "Denominação Social em branco"; 500 - "Total da operação superior ao limite"). Saída esperada: lista contendo filename, código_rejeição e mensagem_correção. Métrica principal: taxa de acerto na identificação do código e correspondência da mensagem. Número que prova sucesso: 90% de correspondência entre código extraído e documentação oficial (meta mínima 70%). Resultado que mata: se o endpoint retornar HTTP 404 ou JSON vazio para XMLs estruturalmente válidos, a funcionalidade falha.

Suposição mais frágil: Que o endpoint https://validar.iti.gov.br permanece ativo e compatível com o esquema de validação atual sem exigir autenticação OAuth ou chave de API não pública.

> Verificação automática: URLs citadas que não estão entre as fontes abertas nesta rodada (tratar como não verificadas): https://validar.iti.gov.br

Feito: etapa Bancada da rodada O007
Pendente: conferência
Próxima tarefa: próxima etapa


## Páginas abertas nesta rodada
- https://nottou.com.br/b/blog/guia-de-erros-da-nfs-e-nacional-significados-e-como-resolver
- https://validadornf.com.br
- https://suporte.marketup.com/hc/pt-br/articles/41914693358868-FISCAL-Lista-de-rejei%C3%A7%C3%B5es-NFS-e
