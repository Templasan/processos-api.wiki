# Conflitos semânticos: o que o merge não pega

Um merge sem conflito de texto não significa que o código continua correto. Duas mudanças podem alterar arquivos diferentes, sem nenhum conflito textual, e ainda assim quebrar o comportamento do sistema quando combinadas.

## Exemplos comuns

- Uma pessoa renomeia um campo em um lugar; outra adiciona código novo usando o nome antigo, em arquivo diferente
- Uma pessoa muda o comportamento de uma função; outra escreve um teste ou uma chamada que dependia do comportamento antigo
- Duas mudanças, cada uma correta isoladamente, juntas violam uma regra de negócio (ex.: duas validações que deveriam ser mutuamente exclusivas)

## Por que isso reforça a necessidade de integração frequente

Quanto mais tempo passa entre integrações, mais mudanças se acumulam sem serem testadas juntas — e conflito semântico só aparece quando o código roda de verdade, não no diff. Isso é outro motivo forte para [[Integrar na main todo dia|Dev-Integrar-na-main-todo-dia]] e manter [[Build auto-testável|Dev-Build-auto-testavel]] com cobertura real, não só compilação.

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]
