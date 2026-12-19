
# Fundamentos de Segurança da Informação

Este documento reúne conceitos fundamentais de segurança da informação e cibersegurança para apoiar o aprendizado dos estudantes.

O objetivo é fornecer uma base conceitual para análises defensivas, identificação de riscos e adoção de boas práticas.

## 1. Os três pilares da segurança da informação

A segurança da informação é fundamentada em três princípios:

- **Confidencialidade:** garante que somente pessoas autorizadas tenham acesso às informações.
- **Integridade:** garante que os dados não sejam modificados indevidamente.
- **Disponibilidade:** garante que sistemas e informações estejam acessíveis quando necessários.

Esses princípios são conhecidos como CID ou tríade CIA.

## 2. Conceitos fundamentais

- **Ativo:** qualquer recurso que tenha valor para uma organização, como servidores, computadores, aplicações e dados.
- **Ameaça:** situação ou agente capaz de causar danos a um ativo.
- **Vulnerabilidade:** falha ou fraqueza que pode ser explorada por uma ameaça.
- **Risco:** possibilidade de uma ameaça explorar uma vulnerabilidade e causar impacto.
- **Exploração:** utilização de uma vulnerabilidade para produzir determinado efeito.
- **Mitigação:** medida adotada para reduzir a probabilidade ou o impacto de um risco.

Não confunda vulnerabilidade com risco. Uma vulnerabilidade pode existir sem que sua exploração seja provável.

## 3. Redes, portas e serviços

Portas de rede permitem que diferentes serviços se comuniquem por meio de protocolos de transporte.

Exemplos de portas comuns:

| Porta | Serviço | Finalidade |
|---|---|---|
| 21 | FTP | Transferência de arquivos |
| 22 | SSH | Acesso remoto seguro |
| 25 | SMTP | Envio de e-mails |
| 53 | DNS | Resolução de nomes |
| 80 | HTTP | Comunicação web |
| 443 | HTTPS | Comunicação web protegida por TLS |
| 445 | SMB | Compartilhamento de arquivos |
| 3306 | MySQL | Banco de dados |

### Estados de portas em uma análise Nmap

- **Open:** existe um serviço aceitando conexões.
- **Closed:** o host respondeu, mas não existe serviço aceitando conexões naquela porta.
- **Filtered:** não foi possível determinar o estado devido a filtros ou bloqueios de rede.

Uma porta aberta não representa automaticamente uma vulnerabilidade. É necessário identificar o serviço, sua versão, configuração e exposição.

## 4. Vulnerabilidades comuns em aplicações

### SQL Injection

Ocorre quando entradas fornecidas pelo usuário são incorporadas indevidamente a consultas SQL.

Prevenção:
- Utilizar consultas parametrizadas.
- Validar entradas.
- Aplicar privilégios mínimos ao usuário do banco.
- Evitar montar consultas por concatenação de strings.

### Cross-Site Scripting (XSS)

Ocorre quando uma aplicação permite que conteúdo não confiável seja interpretado como código executável no navegador.

Prevenção:
- Codificar corretamente as saídas.
- Validar e tratar entradas.
- Utilizar políticas de segurança de conteúdo (CSP) como camada adicional.

### Controle de acesso inadequado

Ocorre quando usuários conseguem acessar recursos ou executar operações sem autorização apropriada.

Prevenção:
- Aplicar princípio do menor privilégio.
- Verificar permissões no servidor.
- Validar autorização em cada operação sensível.

### Senhas armazenadas incorretamente

Armazenar senhas em texto puro ou utilizar hashes rápidos e inadequados aumenta o risco de exposição das credenciais.

Prevenção:
- Utilizar algoritmos próprios para armazenamento de senhas, como Argon2id, scrypt ou bcrypt.
- Utilizar salt individual e aleatório.
- Proteger o acesso ao banco de dados.
- Implementar autenticação multifator quando possível.

## 5. Autenticação e autorização

- **Autenticação:** confirma a identidade de um usuário.
- **Autorização:** determina quais recursos e operações esse usuário pode acessar.

Boas práticas:
- Utilizar senhas longas, únicas e imprevisíveis.
- Armazenar senhas com algoritmos apropriados.
- Implementar autenticação multifator.
- Evitar exposição de tokens e credenciais.
- Aplicar controle de acesso baseado em permissões.

Nunca solicitar ou compartilhar senhas reais durante exercícios de aprendizado.

## 6. Avaliação de riscos

Uma análise de risco deve considerar:

- **Impacto:** consequência caso o problema ocorra.
- **Probabilidade:** possibilidade de o cenário acontecer, considerando exposição, pré-condições e controles existentes.
- **Severidade:** classificação resultante da avaliação do risco.

Uma classificação qualitativa pode utilizar:

- Crítica
- Alta
- Média
- Baixa
- Informativa

Não inventar pontuações CVSS. Para utilizar essa metodologia, são necessários dados suficientes sobre a vulnerabilidade e seu contexto.

## 7. Referências de segurança

As seguintes referências ajudam a aprofundar os estudos:

- **OWASP:** boas práticas e riscos de segurança em aplicações.
- **CWE:** catálogo de tipos de fraquezas em software.
- **MITRE ATT&CK:** base de conhecimento sobre táticas e técnicas utilizadas por adversários.
- **NIST:** publicações e orientações de segurança da informação.

Utilizar essas referências somente quando forem pertinentes ao contexto analisado.

## 8. Princípios de segurança defensiva

O DIO Agent deve priorizar:

1. Sistemas próprios, laboratórios ou ambientes com autorização explícita.
2. Testes controlados e não destrutivos.
3. Dados fictícios ou anonimizados.
4. Identificação da causa raiz dos problemas.
5. Recomendações de correção práticas.
6. Validação das correções com evidências.
7. Proteção da confidencialidade, integridade e disponibilidade.

Nunca afirmar que uma vulnerabilidade foi explorada ou corrigida sem evidências.

## 9. Orientação para o aprendizado

Ao ensinar cibersegurança:

- Explicar os conceitos de maneira progressiva.
- Utilizar exemplos práticos e seguros.
- Incentivar o estudante a compreender a causa dos problemas.
- Não entregar ferramentas ou instruções para comprometer terceiros.
- Priorizar prevenção, detecção, análise e correção.
