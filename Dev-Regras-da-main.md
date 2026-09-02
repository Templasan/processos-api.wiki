# Regras da main

A trunk é compartilhada por todo mundo — as regras existem para que ela fique sempre em estado confiável.

## Regras

1. A main nunca fica com o [[Build auto-testável|Dev-Build-auto-testavel]] quebrado — se quebrar, vira [[Build quebrado é prioridade zero|Dev-Build-quebrado-e-prioridade-zero]]
2. Todo commit chega via [[Pull request: abertura e aprovação|Dev-Pull-request-abertura-e-aprovacao]], mesmo sendo pequeno — revisão não é opcional
3. Nenhuma funcionalidade incompleta fica visível para o usuário final — use [[Feature toggles|Dev-Feature-toggles]]
4. Ninguém força push (`push --force`) na main
5. Reverter um commit problemático é sempre uma opção válida e rápida — melhor que deixar a main instável tentando corrigir ao vivo

## Consequência prática

Essas regras só funcionam se o time confiar nelas de fato. Se alguém contorna a regra "porque essa mudança é pequena, não precisa de review", a trunk deixa de ser confiável para todo mundo, não só para quem pulou a etapa.

---

[[Voltar: Trunk-based|Dev-Trunk-based]] | [[Inicio|Home]]
