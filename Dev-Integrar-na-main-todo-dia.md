# Integrar na main todo dia

Regra prática: nenhum trabalho fica isolado do resto do código por mais de um dia. Isso é o que efetivamente diferencia CI de "ter uma ferramenta de CI" — veja [[O que é CI de verdade (e o que não é)|Dev-O-que-e-CI-de-verdade-e-o-que-nao-e]].

## Como viabilizar isso na prática

- Fatiar o trabalho em [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]] que fazem sentido sozinhos
- Trabalho incompleto vai para a trunk atrás de [[Feature toggles|Dev-Feature-toggles]], nunca fica represado numa branch
- Mudança de contrato de dado usa [[Parallel change (expand / contract)|Dev-Parallel-change-expand-contract]] para permitir integração incremental
- Se uma tarefa não cabe em commits que integrem todo dia, ela provavelmente está grande demais — reveja o fatiamento, veja [[Como fatiar uma história grande|Agil-Como-fatiar-uma-historia-grande]]

## O que isso evita

Divergência acumulada. Cada dia sem integrar é um dia a mais de distância entre o seu código e o código de todo mundo — e essa distância cresce mais rápido do que parece.

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]
