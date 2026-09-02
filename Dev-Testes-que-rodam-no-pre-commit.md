# Testes que rodam no pre-commit

Um subconjunto pequeno e muito rápido de verificações que roda localmente antes do commit ser criado — feedback quase instantâneo, antes mesmo de chegar ao [[Pipeline CI/CD|Dev-Pipeline-CI-CD]].

## O que cabe aqui

- Lint e formatação automática
- Testes unitários mais rápidos e diretamente relacionados ao arquivo alterado
- Checagem de segredo acidentalmente commitado

## O que não cabe aqui

Qualquer coisa que demore mais que alguns segundos. Testes de integração, E2E ou a suíte completa ficam para o pipeline (veja [[Suíte de commit vs. suíte noturna|Dev-Suite-de-commit-vs-suite-noturna]]) — pre-commit lento faz as pessoas pularem o hook com `--no-verify`, o que anula o propósito dele.

---

[[Voltar: Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]] | [[Inicio|Home]]
