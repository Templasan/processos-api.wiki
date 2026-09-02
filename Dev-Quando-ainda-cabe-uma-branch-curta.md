# Quando ainda cabe uma branch curta

Trunk-based não significa "proibido usar branch" — significa que branch de feature de vida longa não é o padrão. Uma branch de vida curtíssima (horas, quase nunca mais que um dia) ainda tem uso legítimo.

## Casos aceitáveis

- Um commit único que ainda está sendo ajustado antes de abrir o PR
- Experimentação rápida que talvez nem vire commit
- Um hotfix que precisa de isolamento momentâneo antes de ser revisado com urgência (veja [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]])

## O que caracteriza uso incorreto

Se a branch:
- Vive mais de um dia
- Acumula mais de um commit logicamente distinto
- Está esperando outra coisa terminar antes de poder integrar

...ela deixou de ser uma branch curta e virou uma feature branch disfarçada, com os mesmos problemas descritos em [[Por que saímos de feature branch|Dev-Por-que-saimos-de-feature-branch]].

---

[[Voltar: Trunk-based|Dev-Trunk-based]] | [[Inicio|Home]]
