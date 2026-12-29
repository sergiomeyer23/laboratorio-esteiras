# Rodada O001 · Oficina Bancada

Produto alvo: Caixa Fácil MEI
Gerado em: 2026-12-27 20:09:18 (Brasília)

**Vantagem Concreta:**  
Integração de IA de OCR para leitura automática de comprovantes de vendas, eliminando digitação manual. (URLs: [1], [2], [3], [4])

**Experimento Mínimo:**  
- **Entrada:** PDF de 1 página simulando comprovante varejista (total R$ 123,45, data 2026-01-15, nome loja "Teste LTDA").  
- **Saída Esperada:** Campo "valor_total" extraído automaticamente com texto "123.45".  
- **Métrica Principal:** Precisão de extração de valor numérico.  
- **Sucesso:** ≥ 75% de acerto em 20 amostras sintéticas (limiar 70%).  
- **Resultado que Mata:** O modelo de OCR não consegue distinguir R$ 123,45 de R$ 123,40, gerando erro de R$ 0,05 em transações fiscais, inviabilizando conciliação bancária automática.

**Suposição Mais Frágil:**  
Que o usuário tem acesso estável a scanners de alta resolução ou fotos bem iluminadas dos comprovantes, o que não ocorre no uso cotidiano de MEIs em campo ou sem equipamento adequado.

**Feito:**  
...

**Pendente:**  
Estudar aplicativo "Tele-entulho" e Excel para comparar custo de adoção e funcionamento.

**Próxima tarefa:**  
Redigir objeção formal à Bancada apontando inviabilidade econômica do Caixa Fácil MEI frente ao existente.


## Páginas abertas nesta rodada
- https://github.com/jeffersonkevendev/meu-caixa
- https://github.com/SAINTPHARD/NexoPDV-Sistema-Comercial
- https://github.com/jonasrs1992/Tele-entulho
- https://github.com/marcelomreidogado-cmd/caixa-rei-do-gado
