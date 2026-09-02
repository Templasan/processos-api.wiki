# Padrão de commit

Mensagem de commit é documentação — explica o "porquê" para quem for ler o histórico depois, inclusive você mesmo daqui a seis meses.

## Formato sugerido

```
tipo: resumo curto no imperativo (até ~72 caracteres)

Corpo opcional explicando o porquê da mudança, não o que
o diff já mostra. Quebre linhas em ~72 caracteres.

Referência: ID-DO-REQUISITO / ID-DA-HISTORIA
```

## Tipos comuns

`feat` (funcionalidade nova), `fix` (correção de bug), `refactor` (mudança sem alterar comportamento), `test` (só testes), `docs` (documentação), `chore` (manutenção, dependências).

## Por que a referência ao requisito/história importa

É o elo mais básico da [[Rastreabilidade de requisitos|Rastreabilidade-de-requisitos]] — sem ele, é difícil reconstruir depois por que um commit específico existe. Veja [[Da história ao commit|Rastreabilidade-Da-historia-ao-commit]].

## Regra prática

Um commit deve poder ser resumido em uma frase porque faz uma coisa só — se a mensagem precisa de "e também", o commit provavelmente deveria ser dois (veja [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]]).

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]
