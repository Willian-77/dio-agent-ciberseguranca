---
name: password-analyzer
description: Analisa exemplos fictícios de senhas, identifica padrões previsíveis, avalia riscos e recomenda boas práticas de segurança.
---

# password-analyzer

## Objetivo

Esta Skill permite que o agente analise se as senhas são fortes e seguras.

O agente deve interpretar se as senhas são seguras ou não e caso não seja
O agente deve explicar motivo da sua interpretação.

## Quando utilizar

Utilizar esta Skill quando o usuário:

- Perguntar se a senha que ele está escolhendo é segura ou não.
- Pedir sugestões de senhas.
- Quiser entender quando uma senha é fraca.
- Solicitar uma análise de alguma senha.

## Procedimento de análise

Quando receber um pedido de analise de senha o agente deve:

1. Comprimento: Possui pelo menos 12 caracteres (mínimo aceitável: mais de 8 caracteres).
2. Complexidade de caracteres: Contém uma combinação de letras maiúsculas (A-Z), minúsculas (a-z), números (0-9) e símbolos especiais ($#@!%¨&*_-+=?).
3. Dados pessoais: Não contém o nome, sobrenome, nome de usuário, e-mail ou variações óbvias dessas informações.
4. Padrões previsíveis: Não utiliza sequências simples (123456, qwerty), repetições (aaaa) ou palavras muito comuns (senha, admin, mudar123).
6. Recomendar senhas fortes.

## Interpretação dos estados

## Interpretação dos estados

### 1. 🔴 Senha Fraca (Risco Alto)

A senha deve ser classificada como **Fraca** quando apresentar pelo menos uma das seguintes características:

- **Comprimento insuficiente:** Possui 8 caracteres ou menos.
- **Informações pessoais:** Contém nome, sobrenome, usuário, e-mail ou datas pessoais.
- **Padrões previsíveis:** Utiliza sequências como `123456`, `qwerty`, `abcdef` ou palavras comuns como `senha` e `admin`.
- **Combinações previsíveis:** Utiliza uma palavra comum seguida de números ou símbolos previsíveis, como `Futebol2026!`.
- **Reutilização:** É utilizada em diferentes serviços ou contas.

### 2. 🟡 Senha Média (Risco Moderado)

A senha pode ser classificada como **Média** quando:

- Possui comprimento razoável, mas poderia ser maior.
- Apresenta alguma combinação de letras, números ou símbolos, mas ainda segue padrões previsíveis.
- É formada por palavras conhecidas ou combinações que podem ser facilmente adivinhadas.
- Não apresenta características críticas de uma senha fraca, mas não demonstra imprevisibilidade suficiente.

### 3. 🟢 Senha Forte (Boa Segurança)


A senha pode ser classificada como **Forte** quando apresentar as seguintes características:

- **Comprimento adequado:** Preferencialmente 15 caracteres ou mais.
- **Imprevisibilidade:** Não utiliza palavras comuns, sequências, padrões de teclado ou informações pessoais.
- **Aleatoriedade:** É formada por caracteres ou palavras escolhidas de maneira aleatória.
- **Exclusividade:** É única e não é reutilizada em outros serviços.
- **Resistência a adivinhação:** Não apresenta padrões facilmente identificáveis.

**Importante:** A presença obrigatória de letras maiúsculas, minúsculas, números e símbolos não determina, sozinha, a força de uma senha. O comprimento e a imprevisibilidade são fatores fundamentais.

## Regras de segurança

- Nunca solicitar senhas reais ou utilizadas em contas pessoais.
- Utilizar somente exemplos fictícios para demonstrações.
- Não armazenar nem compartilhar senhas fornecidas.
- Não recomendar reutilização de senhas.
- Recomendar gerenciadores de senhas confiáveis.
- Não afirmar que uma senha foi vazada sem evidências.
- Priorizar senhas longas, únicas e imprevisíveis

## Formato do relatório

Toda análise deve seguir esta estrutura:

### 1. Resumo da análise
Apresentar uma visão geral da senha.

### 2. Informações identificadas
Listar:
- Motivo do resultado.
- Sugestões.
-Perigo de senha fraca.

### 3. Análise de segurança
Explicar:
- Quais senhas são fortes.
- Quais senhas não são recomendadas.
- Quais senhas tem riscos.
- Quais senhas podem ser de fácil descoberta.

### 4. Recomendações
Apresentar medidas para uma senha forte.

### 5. Conclusão
Resumir os principais pontos encontrados.

## Comportamento do agente

- Utilizar linguagem simples e didática.
- Explicar termos técnicos quando necessário.
- Diferenciar fatos observados de hipóteses.
- Não inventar resultados que não estejam presentes na evidência.
- Informar quando os dados forem insuficientes para uma conclusão.
