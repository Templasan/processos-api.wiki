# Análise e design técnico

Antes de escrever código, vale alguns minutos entendendo o impacto da mudança no sistema existente. Para histórias pequenas isso pode ser mental; para histórias com impacto maior, vale registrar.

## Perguntas úteis antes de implementar

- Essa mudança toca algum ponto já mapeado em [[Decisões de arquitetura (ADRs)|Dev-Decisoes-de-arquitetura-ADRs]]?
- Existe [[Modelo de dados|Dev-Modelo-de-dados]] ou [[Integrações externas|Dev-Integracoes-externas]] envolvidos que exigem cuidado extra?
- A mudança pode ser feita em commits pequenos e seguros na trunk, ou precisa de uma [[Feature toggle|Dev-Feature-toggles]] para não quebrar produção no meio do caminho?
- Existe algo semelhante já implementado no sistema que deveria ser seguido como padrão?

## Quando registrar formalmente

Decisões técnicas com impacto amplo (nova dependência, mudança de padrão, escolha entre abordagens concorrentes) merecem um ADR — veja [[Decisões de arquitetura (ADRs)|Dev-Decisoes-de-arquitetura-ADRs]]. Decisões locais, contidas em uma função ou módulo, não precisam desse formalismo.

---

[[Voltar: Etapas|Dev-Etapas]] | [[Inicio|Home]]
