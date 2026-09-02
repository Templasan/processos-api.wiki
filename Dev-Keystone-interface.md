# Keystone interface

Numa mudança grande, dividida em vários commits pequenos, o "keystone" é a última peça que efetivamente ativa o novo comportamento — como a pedra-chave de um arco, que só torna a estrutura funcional quando é colocada.

## Como usar

Ao dividir uma mudança grande (ex.: uma nova integração externa) em vários commits pequenos integrados à trunk, a maior parte do trabalho pode entrar "inerte" — código novo que existe mas ainda não é chamado por ninguém, ou está atrás de uma [[Feature toggle|Dev-Feature-toggles]] desligada. O commit "keystone" é o que liga esse trabalho ao restante do sistema — geralmente o que ativa a toggle, ou o que troca a chamada antiga pela nova.

## Por que isso ajuda

Permite revisar e integrar a maior parte do trabalho aos poucos, com risco baixo (código inerte não afeta ninguém), e concentrar a atenção extra de revisão só no commit final que efetivamente muda o comportamento em produção.

---

[[Voltar: Trunk-based|Dev-Trunk-based]] | [[Inicio|Home]]
