# Lab Dores BR · execução 014

Público: oficina mecânica
Gerado em: 2026-12-31 15:43:45 (Brasília)

## Dor
- Tarefa: registrar manualmente cada retorno de veículo como ordem de serviço
- Custo para o negócio: horas do mecânico refazendo serviço e perda de confiança do cliente, sem visibilidade do volume real
- Fonte: https://bruningsistemas.com.br/retrabalho-na-oficina-mecanica — trecho conferido pelo código: "o carro que volta entra como um serviço “sem custo” ou nem entra no sistema"

## Quem paga
- Quem paga: Oficinas mecânicas brasileiras que já assinam sistemas de gestão para controle de OS e histórico por placa
- Por que pagaria (hipótese): Para registrar cada retorno como OS e ter visibilidade do volume real de retrabalho, reduzindo horas do mecânico e perda de confiança do cliente
- Alternativa paga: Sistema de gestão para oficina mecânica Garage (oficina.app)
- Preço publicado: R$73,90/mês (Essential) e R$99,90 (Premium)
- Fonte: https://oficina.app/quanto-custa-sistema-para-oficina — trecho conferido pelo código: "O Garage começa em R$73,90/mês (Essential) e R$99,90 (Premium)"

## Vantagem
- Alternativa simples: Hoje o carro que volta entra como serviço "sem custo" ou nem entra no sistema, e o retorno é resolvido no improviso.
- Vantagem concreta: Registrar cada retorno como OS vinculada ao serviço anterior permite saber quantas horas a equipe gastou refazendo e separar retrabalho de defeito diferente.
- Maior risco: Sem disciplina de registro, o retorno continua virando opinião e ninguém enxerga o volume real de retrabalho.

## Experimento
- Entrada: 100 ordens de serviço sintéticas de retorno, cada uma com OS anterior, reclamação, mecânico e horas gastas
- Saída esperada: relatório com horas totais de retrabalho e contagem de retornos classificados como retrabalho ou defeito diferente
- Métrica: percentual de retornos corretamente classificados como retrabalho versus defeito diferente
- Meta de sucesso: acerto >= 90% na classificação e 100% das horas registradas
- Limite de reprovação: acerto < 75% ou mais de 10% das horas não registradas

## Decisão
Decisão: INVESTIGAR

- Motivo: Há dor concreta de retrabalho sem visibilidade do volume real e alternativa paga com preço publicado.
- Próximo passo verificável: Gerar 100 ordens de serviço sintéticas de retorno com OS anterior, reclamação, mecânico e horas, rodar a classificação e validar acerto >= 90% e 100% das horas registradas.

Feito: dor levantada
Pendente: executar o próximo passo.
Próxima tarefa: Gerar 100 ordens de serviço sintéticas de retorno com OS anterior, reclamação, mecânico e horas, rodar a classificação e validar acerto >= 90% e 100% das horas registradas.

## Páginas abertas nesta rodada
- https://bruningsistemas.com.br/retrabalho-na-oficina-mecanica (Página web, sem data)
- https://oficina.app/quanto-custa-sistema-para-oficina (Página web, sem data)
- https://autoflowapp.com.br/planos (Página web, sem data)
- https://github.com/ZohaibCodez/bayflow-auto-repair-shop-management (GitHub, 2026-10-10)
