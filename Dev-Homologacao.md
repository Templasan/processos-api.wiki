# Homologação

Validação em ambiente próximo de produção, antes do deploy final — ver [[Ambientes (dev / staging / prod)|Dev-Ambientes-dev-staging-prod]] para a definição de cada ambiente.

## Quando é necessária

Em fluxo trunk-based com feature toggles, boa parte das mudanças já pode ser validada diretamente em produção, atrás de toggle desligada para o público geral. Homologação manual dedicada fica reservada para mudanças de maior risco: alterações de fluxo de pagamento, migração de dado sensível, integrações externas novas.

## O que validar

- Comportamento fim a fim, com dados o mais realistas possível
- Que a [[Feature toggle|Dev-Feature-toggles]] correspondente liga e desliga sem efeito colateral
- Que a mudança não quebrou nada fora do escopo da história (regressão)

Homologação não substitui teste automatizado — ela cobre o que é caro ou arriscado demais para testar só em produção, não o que já deveria estar coberto por [[Testes|Dev-Testes]].

---

[[Voltar: Etapas|Dev-Etapas]] | [[Inicio|Home]]
