# Observatório · rodada 021

Tema do refoco: modelos pequenos e provedores gratuitos
Gerado em: 2026-12-30 15:28:13 (Brasília)

## Sinal
- Fine-tuning de SLMs com LoRA eleva a acurácia de classificação em 15,4 pontos percentuais, de 6,8% para 63,6%, em detecção de vulnerabilidades CWE em C/C++.
- Fonte: https://arxiv.org/abs/2612.47034 — trecho conferido pelo código: "fine-tuning raises classification accuracy by 15.4 percentage points"

## Consistência
Consistente como média de quatro modelos, mas pontual em utilidade real: CWE exact-match médio é só 25,75% e nenhum modelo supera o F1 do preditor trivial sempre-vulnerável (0,697); muito do ganho reflete aprendizado do formato de saída, não acurácia de implantação.

## Ponte para o Brasil
No Brasil, auditorias de código em C/C++ para setores regulados (energia, fintechs) exigem execução on-premise por LGPD e custo de API, mas a acurácia de 63,6% ainda é baixa para produção.

## Quem paga
- Quem paga: times de segurança de fintechs brasileiras que auditam código C/C++ em ambientes regulados
- Por que pagaria (hipótese): para reduzir custo de API externa em pipelines CI/CD e manter dados sensíveis localmente
- Alternativa paga: APIs de IA do Google Cloud / Gemini Enterprise
- Preço publicado: US$300 em créditos para clientes novos
- Fonte: https://cloud.google.com/ai/apis?hl=pt-BR — trecho conferido pelo código: "Clientes novos ganham US$ 300 em créditos para executar, testar e implantar cargas de trabalho."

## Peça aberta para teste local
- Peça técnica: microsoft/PhiCookBook (https://github.com/microsoft/PhiCookBook)
- Licença: MIT (conferida na API do GitHub)
- Atividade: último envio em 2026-12-24, 3917 estrelas

## Contraprova
Não há evidência de adoção de SLMs fine-tuned para CWE no Brasil; ferramentas SAST tradicionais (SonarQube, Semgrep) já cobrem análise estática sem IA generativa local.

## Direção
DESCARTADO para teste local

- Pergunta verificável: Quantas empresas brasileiras de desenvolvimento de software auditam código C/C++ com SAST local e pagariam por um modelo de 1,5B parâmetros treinado em CWE?
- Próximo passo verificável: Levantar em 30 dias uma lista de 10 empresas brasileiras que mantêm repositórios C/C++ críticos e verificar se alguma já usa modelo local de IA para segurança de código.

Feito: rodada 021 de Observatório
Pendente: executar o próximo passo.
Próxima tarefa: Levantar em 30 dias uma lista de 10 empresas brasileiras que mantêm repositórios C/C++ críticos e verificar se alguma já usa modelo local de IA para segurança de código.

## Páginas abertas nesta rodada
- https://arxiv.org/abs/2612.47034 (arXiv, 2026-12-29)
- https://arxiv.org/abs/2612.46551 (arXiv, 2026-12-29)
- https://arxiv.org/abs/2612.44518 (arXiv, 2026-12-28)
- https://arxiv.org/abs/2612.33432 (arXiv, 2026-12-20)
- https://cloud.google.com/ai/apis?hl=pt-BR (Página web, sem data)
- https://github.com/microsoft/PhiCookBook (GitHub, 2026-12-24)
- https://github.com/breezedeus/Pix2Text (GitHub, 2026-08-23)
