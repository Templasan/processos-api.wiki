# Code review

Toda mudança passa por revisão de outra pessoa antes de ser considerada pronta — mesmo em fluxo trunk-based. O que muda é a forma: veja [[Code review sem PR longo|Dev-Code-review-sem-PR-longo]] para as técnicas que mantêm isso rápido.

## O que o revisor observa

- O código faz o que a história pede, nem mais nem menos
- Legibilidade e nomes claros — o revisor deveria entender sem precisar perguntar o óbvio
- Cobertura de teste condizente com o risco da mudança
- Nada que viole convenções registradas em [[Padrões de código e convenções|Dev-Padroes-de-codigo-e-convencoes]]
- Segurança básica: segredos não commitados, entradas não confiáveis validadas (veja [[Segurança e gestão de segredos|Dev-Seguranca-e-gestao-de-segredos]])

## Como revisar bem

Priorize comentários que bloqueiam (correção, segurança, quebra de contrato) separados de sugestões de estilo. Aprovar com ressalvas menores é melhor do que travar um PR pequeno por preferência pessoal — isso é o que permite manter [[PR de vida curta (horas, não dias)|Dev-PR-de-vida-curta-horas-nao-dias]].

---

[[Voltar: Etapas|Dev-Etapas]] | [[Inicio|Home]]
