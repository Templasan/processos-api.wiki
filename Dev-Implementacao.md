# Implementação

Trabalhamos em [[Trunk-based|Dev-Trunk-based]]: código é integrado à branch principal em commits pequenos e frequentes, não acumulado em uma branch longa até "terminar a feature".

## Práticas esperadas

- [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]], cada um seguindo o [[Padrão de commit|Dev-Padrao-de-commit]]
- [[Integrar na main todo dia|Dev-Integrar-na-main-todo-dia]] — não guardar trabalho isolado por mais de um dia
- Funcionalidade incompleta fica protegida por [[Feature toggles|Dev-Feature-toggles]], não por branch separada
- Mudanças que afetam contrato de dados usam [[Parallel change (expand / contract)|Dev-Parallel-change-expand-contract]] para não quebrar nada no meio do caminho
- Todo commit precisa manter o [[Build auto-testável|Dev-Build-auto-testavel]] passando

## Por que isso importa

Commits pequenos e integração frequente reduzem o custo de um merge dar errado e tornam o [[Code review|Dev-Code-review]] mais rápido e mais preciso — é muito mais fácil revisar 50 linhas com contexto claro do que 2000 linhas de uma vez.

---

[[Voltar: Etapas|Dev-Etapas]] | [[Inicio|Home]]
