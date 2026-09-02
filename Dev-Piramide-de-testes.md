# Pirâmide de testes

```
        /\
       /  \      E2E (poucos, lentos, caros)
      /----\
     /      \    Integração (moderados)
    /--------\
   /          \  Unitários (muitos, rápidos, baratos)
  /------------\
```

## Por que essa proporção

Testes unitários são rápidos e baratos de escrever e manter — devem ser a maioria, cobrindo lógica de negócio isolada. Testes de integração validam que as peças conversam entre si (banco, filas, chamadas entre módulos). Testes ponta a ponta (E2E) validam o fluxo completo do ponto de vista do usuário, mas são lentos, caros de manter e mais frágeis — por isso ficam reservados para os fluxos mais críticos.

## Sinal de pirâmide invertida

Se a maior parte da cobertura vem de testes E2E, o [[Build de dez minutos|Dev-Build-de-dez-minutos]] fica inviável e a suíte fica frágil (quebra por motivos não relacionados à mudança). Isso costuma indicar que a lógica de negócio não está isolada o suficiente para ser testada em unitário.

---

[[Voltar: Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]] | [[Inicio|Home]]
