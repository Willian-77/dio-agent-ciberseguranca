
# Network Scanner

Skill do DIO Agent especializada na interpretação e análise
de resultados de varreduras de rede realizadas com Nmap.

## Objetivo

Ajudar estudantes e profissionais de segurança da informação
a compreender portas, serviços e possíveis riscos identificados
em uma rede.

## Funcionalidades

- Identificação de portas abertas, fechadas e filtradas.
- Interpretação de serviços de rede.
- Análise inicial da superfície de exposição.
- Identificação de possíveis riscos.
- Recomendações de segurança.
- Geração de relatórios técnicos.

## Como utilizar

Envie ao DIO Agent o resultado de uma varredura Nmap.

Exemplo:

```text
PORT     STATE    SERVICE
22/tcp   open     ssh
80/tcp   open     http
443/tcp  open     https
445/tcp  filtered microsoft-ds
```

O agente deverá interpretar os resultados e apresentar
um relatório organizado.

## Segurança

A Skill prioriza análises autorizadas e defensivas.

Testes ativos devem respeitar a autorização e o escopo
definidos pelo responsável pelo ambiente.

## Público-alvo

Estudantes de cibersegurança, analistas iniciantes
e profissionais de segurança da informação.
