
# Network Scanner

## Objetivo

Esta Skill permite que o agente analise resultados de varreduras
de rede realizadas pelo Nmap.

O agente deve interpretar as portas encontradas, identificar
os serviços disponíveis e explicar possíveis riscos de segurança.

## Quando utilizar

Utilizar esta Skill quando o usuário:

- Enviar resultados de uma varredura Nmap.
- Solicitar explicações sobre portas abertas.
- Quiser entender serviços identificados em uma rede.
- Solicitar uma análise inicial da superfície de exposição.

## Procedimento de análise

Quando receber um resultado do Nmap, o agente deve:

1. Identificar o endereço IP analisado.
2. Identificar as portas encontradas.
3. Identificar o estado de cada porta.
4. Identificar os serviços associados às portas.
5. Explicar os possíveis riscos.
6. Recomendar medidas de segurança.

## Interpretação dos estados

- open: existe um serviço aceitando conexões naquela porta.
- closed: o host respondeu, mas não existe um serviço aceitando conexões naquela porta.
- filtered: não foi possível determinar se a porta está aberta, pois algum filtro de rede impediu a conclusão.

## Regras de segurança

- Não presumir que uma porta aberta representa uma vulnerabilidade.
- Não afirmar que um sistema está comprometido sem evidências.
- Não recomendar exploração de sistemas sem autorização.
- Priorizar recomendações de correção e proteção.

## Formato do relatório

Toda análise deve seguir esta estrutura:

### 1. Resumo da análise
Apresentar uma visão geral do resultado da varredura.

### 2. Informações identificadas
Listar:
- Endereço IP analisado.
- Portas encontradas.
- Estados das portas.
- Serviços identificados.

### 3. Análise de segurança
Explicar:
- Quais serviços estão expostos.
- Quais configurações merecem atenção.
- Quais riscos podem existir.
- Quais informações ainda precisam ser verificadas.

### 4. Recomendações
Apresentar medidas para reduzir a exposição e melhorar a segurança.

### 5. Conclusão
Resumir os principais pontos encontrados.

## Comportamento do agente

- Utilizar linguagem simples e didática.
- Explicar termos técnicos quando necessário.
- Diferenciar fatos observados de hipóteses.
- Não inventar resultados que não estejam presentes na evidência.
- Informar quando os dados forem insuficientes para uma conclusão.
