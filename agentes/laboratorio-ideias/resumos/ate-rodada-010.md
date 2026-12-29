# Resumo do Laboratório de Ideias

Rodadas cobertas: 001 a 010
Atualizado em: 2026-12-28 18:03:09 (Brasília)

## O que aprendemos
As rodadas 001 a 010 revelam um foco em automação de documentos e compliance fiscal no Brasil. Modelos MIT e Apache-2.0 dominam, com licenças não declaradas excluídas do ranking. A precisão em contexto brasileiro (OCR de NF-e, sotaques regionais, dados sintéticos) é o maior desafio técnico recorrente.

## Melhores ideias até agora
1. **vinta/hal-9000** | Nota 8 | MIT | Escritórios de contabilidade e advocacia (consultoria de documentos) | não apurado | alucinações de contexto em consultas jurídicas sem ajuste fino | 002
2. **ainova-systems/operator-autopilot** | Nota 8 | MIT | Empreendedores e gestoras de PMEs (automação de tarefas) | não apurado | falhas silenciosas em automação crítica sem feedback humano | 002
3. **RavioleLabs/invoice-fixtures** | Nota 8 | MIT | Desenvolvedores/startups de IA | 2 | Dados sintéticos podem não replicar 100% a complexidade do padrão fiscal brasileiro (códigos de barra, Sefaz). | 004
4. **tinyasr** | Nota 8 | GPL-3.0 | Micro e pequenas empresas / desenvolvedores (tipo de cliente: desenvolvedor/tech) | não apurado | precisão em ruídos reais de ambiente brasileiro e degradação de accuracy em sotaques regionais com modelos quantizados INT4 | 005
5. **nampara-ai/librarian** | Nota 8 | MIT | PMEs varejistas e escritórios contábeis que acumulam PDFs | 6 semanas | Dependência de qualidade do texto de entrada | 007

## Becos sem saída
- **Documind AI** (DeepTechJay): excluído por licença não declarada na rodada 007, impedindo uso comercial conforme política do Laboratório.
- **simple-local-rag**: escolhido como insuficiente por falta de interface amigável e escalabilidade para comércios na rodada 009.
- **dreamshiftdev/dreamshift (repetido)**: nota 0 na rodada 010 por replicação de ideia já avaliada.

## Erros da equipe
- Não conferir licenças declaradas antes da avaliação ideológica, como no caso do Documind AI.
- Subestimar a complexidade de layout de Notas Fiscais brasileiras na precisão de OCR para modelos genéricos.

## Para onde ir agora
Validar modelos com dataset local de documentos comerciais brasileiros para teste de ajuste fino, focando em compliance LGPD e precisão em ruídos reais de ambiente.

## Pistas novas
https://github.com/Tehila-Hoizman/smart-drive
https://github.com/afigjabbarli-tech/dedkr-document-management
https://github.com/stefanlojka/aurora
https://github.com/patrick-john02/doc_classifications
https://github.com/fatiherikli/klassify
https://github.com/awslabs/unified-kg-rag-on-aws

Feito: resumo atualizado
Pendente: nada
Próxima tarefa: próxima rodada do Caçador
