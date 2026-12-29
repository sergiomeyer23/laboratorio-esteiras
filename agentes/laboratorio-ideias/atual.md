# Resumo do Laboratório de Ideias

Rodadas cobertas: 001 a 015
Atualizado em: 2026-12-29 08:02:38 (Brasília)

## O que aprendemos

- Licenças não declaradas impedem uso comercial no Brasil; projetos MIT/Apache são prioridade.
- Modelos de linguagem open-source exigem ajuste fino para contexto jurídico/financeiro brasileiro.
- Hardware comum suporta inferência, mas dependência de APIs externas gera custos recorrentes.
- Dados sintéticos ainda não replicam 100% a complexidade do padrão fiscal brasileiro (códigos de barra, Sefaz).
- Transcrição em português com Whisper Medium roda localmente sem custos de API.

## Melhores ideias até agora (até 5, com nota, quem paga e o que falta provar)

1. aakashnath/InvoiceGuard-AI | 9 | Empresa (PME/Contábil) | 2 semanas | Falta provar viabilidade em hardware comum sem API keys de concorrentes
2. talonicdev/talonic-python | 9 | Empresa (PME/Contábil) | 2 semanas | Falta provar independência de APIs externas para processamento completo
3. Whisper Medium Português | 5 | desenvolvedores/usuários | gratuito (código aberto) | Não apurado se modelo "medium" comprova economia real para usuário final em cenários reais
4. analyticTalesmith/invoice-ocr-llm-finetune | 8 | Desenvolvedor (Indie/Estúdio) | 4 semanas | Falta provar que finetuning é viável sem pesos pré-treinados especializados
5. lektohq/lekto | 8 | empresas de médio/grande porte que exigem compliance e auto-hospedagem | 4 semanas | Curva de implantação exige conhecimento técnico interno; risco de adoção sem suporte

## Becos sem saída

- analyticTalesmith/invoice-ocr-llm-finetune: complexidade de finetuning e falta de pesos tornam projeto tecnicamente desafiador para não especialistas.
- InvoiceGuard-AI e talonicdev/talonic-python: embora notas 9, dependência de API keys de concorrentes limita autonomia de longo prazo.
- buildmind-ai: licença não declarada impede uso comercial seguro; projeto fora do ranking até licença definida.
- document-scanner: dependência de chaves de API externas gera custos recorrentes, inviabilizando modelo "offline" prometido.
- Vyapaar_Intelligence e gridpulse: risco legal por licença não declarada bloqueia uso no Brasil; necessitam substituição por alternativas com licença MIT/Apache.

## Erros da equipe

- Não validar licenças antes de incluir ideias no ranking; projetos sem licença declarada foram admitidos inadvertidamente.
- Subestimar curva de conhecimento técnico necessário para implantação de modelos open-source em ambientes de PMEs.
- Ignorar dependências de APIs externas como fator de custo recorrente para soluções autoproclamadas "offline".
- Descartar Whisper Medium Português precocemente sem avaliar casos de uso para dictado local sem internet.
- Priorizar notas altas sem conferir viabilidade prática de deploy em hardware comum.

## Para onde ir agora

- Substituir projetos sem licença declarada por alternativas MIT/Apache para garantir liberdade de uso e modificação.
- Focar em projetos que demonstrem funcionamento em hardware comum sem dependência de APIs externas.
- Desenvolver guias de finetuning simplificados para modelos de linguagem em contexto brasileiro.
- Validar modelos de transcrição Whisper em sotaques regionais e ruídos reais de ambiente brasileiro.
- Priorizar projetos auto-hospedados que atendam exigências de compliance e privacidade de dados.

## Pistas novas

- https://github.com/aakashnath/InvoiceGuard-AI
- https://github.com/talonicdev/talonic-python
- https://huggingface.co/jlondonobo/whisper-medium-pt
- https://github.com/AndreasDietzel/document-scanner
- https://arxiv.org/abs/2612.43837
- https://github.com/lektohq/lekto

Feito: resumo atualizado
Pendente: nada
Próxima tarefa: próxima rodada do Caçador
