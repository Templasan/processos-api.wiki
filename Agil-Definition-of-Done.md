# Definition of Done

Checklist que define quando uma história está de fato pronta — não "código escrito", mas entregue com qualidade e visível em produção (ou pronta pra ser).

## Critérios sugeridos

- [ ] Todos os [[Critérios de aceite|Agil-Criterios-de-aceite]] atendidos
- [ ] Código passou por [[Code review|Dev-Code-review]] e foi integrado à trunk
- [ ] Testes automatizados cobrindo o comportamento, conforme [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]]
- [ ] Pipeline de CI passando, veja [[Pipeline CI/CD|Dev-Pipeline-CI-CD]]
- [ ] Sem impacto negativo perceptível em observabilidade/erros após o deploy, veja [[Observabilidade e logs|Dev-Observabilidade-e-logs]]
- [ ] Documentação relevante atualizada (wiki, ADR, changelog)
- [ ] Demonstrável na [[Review / Demo|Agil-Review-Demo]]

## Diferença para Definition of Ready

A [[Definition of Ready|Agil-Definition-of-Ready]] é o portão de **entrada** no ciclo; a Definition of Done é o portão de **saída**. Uma história pode estar "Ready" e, ainda assim, não passar no "Done" se algo foi descoberto durante a implementação — nesse caso, ela volta para refinamento antes de ser considerada concluída.

---

[[Voltar: Fluxo agil|Agil-Fluxo-agil]] | [[Inicio|Home]]
