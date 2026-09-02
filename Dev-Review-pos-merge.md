# Review pós-merge

Para mudanças de risco muito baixo, o commit é integrado direto na trunk e revisado logo depois, em vez de esperar aprovação antes de integrar. Prioriza velocidade de integração sobre o portão prévio de aprovação.

## Quando é aceitável

- Correção trivial e óbvia (typo, ajuste de log, atualização de dependência menor)
- O autor tem alto contexto e confiança do time naquela área específica do código
- O risco de reverter, se algo estiver errado, é baixo e rápido

## Quando não usar

Mudança que afeta comportamento visível ao usuário, dado sensível, segurança (veja [[Segurança e gestão de segredos|Dev-Seguranca-e-gestao-de-segredos]]) ou contrato entre times — esses casos sempre passam por [[PR de vida curta (horas, não dias)|Dev-PR-de-vida-curta-horas-nao-dias]] antes de integrar.

## Responsabilidade do autor

Quem usa review pós-merge assume a responsabilidade de reverter o próprio commit rapidamente se o revisor apontar problema depois — não é "menos revisão", é revisão reordenada.

---

[[Voltar: Code review sem PR longo|Dev-Code-review-sem-PR-longo]] | [[Inicio|Home]]
