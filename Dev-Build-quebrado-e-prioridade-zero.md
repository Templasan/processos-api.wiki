# Build quebrado é prioridade zero

Enquanto a trunk está com o build quebrado, ninguém mais consegue integrar com confiança — o problema de uma pessoa vira o problema do time inteiro.

## Regra prática

- Build quebrado na trunk interrompe qualquer outro trabalho até ser corrigido ou revertido
- Quem quebrou tem responsabilidade primária de corrigir, mas qualquer pessoa do time pode e deve ajudar
- Se a correção não é óbvia em poucos minutos, reverta o commit e investigue com calma depois — trunk vermelha por muito tempo é pior do que um revert
- Não se some novos commits em cima de uma trunk quebrada, mesmo que "não relacionados" — isso mistura causas e atrasa o diagnóstico

## Por que isso não é exagero

Trunk quebrada bloqueia deploys (veja [[Deploy|Dev-Deploy]]) e destrói a confiança do time no próprio pipeline. Se build quebrado vira algo "normal" e demorado de corrigir, o time para de confiar no sinal verde/vermelho — e aí o [[Build auto-testável|Dev-Build-auto-testavel]] perde o sentido.

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]
