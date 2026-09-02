# Decisões de arquitetura (ADRs)

Um ADR (Architecture Decision Record) registra uma decisão técnica importante, o contexto em que foi tomada e as alternativas consideradas — para que, no futuro, ninguém precise adivinhar "por que isso foi feito assim".

## Quando escrever um ADR

- Escolha entre abordagens técnicas concorrentes, com trade-offs reais
- Adoção de uma dependência/biblioteca nova de peso
- Mudança que afeta [[Modelo de dados|Dev-Modelo-de-dados]] ou [[Integrações externas|Dev-Integracoes-externas]] de forma estrutural
- Qualquer decisão que, se questionada daqui a um ano, exigiria mais do que "porque sim" como resposta

Decisões pequenas e locais (dentro de uma função, sem impacto amplo) não precisam desse formalismo — veja [[Análise e design técnico|Dev-Analise-e-design-tecnico]].

## Formato sugerido

```
# ADR NNNN: título curto da decisão

Status: proposto / aceito / substituído por ADR-XXXX
Contexto: qual problema motivou essa decisão
Decisão: o que foi decidido
Alternativas consideradas: o que mais foi avaliado, e por que não foi escolhido
Consequências: o que essa decisão implica, positivo e negativo
```

ADRs não são editados depois de aceitos — se a decisão muda, cria-se um novo ADR que referencia e substitui o anterior, preservando o histórico.

---

[[Voltar: arquitetura|Dev-arquitetura]] | [[Inicio|Home]]
