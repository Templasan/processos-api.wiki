# Critérios de aceite

Definem, de forma objetiva, quando uma história está funcionalmente pronta. São o contrato entre PO, Dev Team e QA sobre o comportamento esperado.

## Formato

```
Dado [contexto/estado inicial]
Quando [ação realizada]
Então [resultado esperado]
```

Uma história pode (e geralmente deve) ter mais de um critério, cobrindo o caminho principal e os casos de borda relevantes.

## Boas práticas

- Escreva do ponto de vista de comportamento observável, não de implementação interna
- Cada critério deve ser verificável por um teste, manual ou automatizado
- Evite critérios que dependam de interpretação ("deve ser rápido" → prefira "deve responder em até 2s")
- Critérios não substituem regra de negócio geral — veja [[Regras de negócio vs. critério de aceite|Agil-Regras-de-negocio-vs-criterio-de-aceite]]

Critérios de aceite bem escritos são a base para a [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]] e para a [[Definition of Done|Agil-Definition-of-Done]].

---

[[Voltar: Fluxo agil|Agil-Fluxo-agil]] | [[Inicio|Home]]
