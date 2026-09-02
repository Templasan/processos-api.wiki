# Padrões de código e convenções

Convenções compartilhadas reduzem a carga cognitiva de ler código de outra pessoa e deixam o [[Code review|Dev-Code-review]] mais rápido, porque libera o revisor para focar em lógica em vez de estilo.

## O que costuma valer a pena padronizar

- Formatação e lint, automatizados (idealmente aplicados no [[Testes que rodam no pre-commit|Dev-Testes-que-rodam-no-pre-commit]], não discutidos manualmente em review)
- Convenção de nomenclatura de arquivos, classes, funções e variáveis
- Estrutura de pastas e onde cada tipo de código deve viver
- Padrão de tratamento de erro e logging (veja [[Observabilidade e logs|Dev-Observabilidade-e-logs]])
- Convenções específicas da stack usada no projeto

## Como manter isso vivo

Preferir automação (lint/formatter configurado) a regra só documentada — regra que só existe em texto é lembrada de forma inconsistente. Quando surge desacordo real sobre um padrão, resolve-se uma vez, documenta-se aqui, e o time segue — reabrir a discussão a cada PR é desperdício.

---

[[Voltar: arquitetura|Dev-arquitetura]] | [[Inicio|Home]]
