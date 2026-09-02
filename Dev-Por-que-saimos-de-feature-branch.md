# Por que saímos de feature branch

## Os problemas que o modelo de feature branch trazia

- **Merge tardio e doloroso** — quanto mais tempo uma branch vive isolada, mais ela diverge da main, e maior o conflito quando finalmente é integrada
- **Conflitos semânticos escondidos** — o Git resolve conflito de texto, mas duas branches podem mudar comportamentos que colidem sem gerar conflito de merge algum, veja [[Conflitos semânticos: o que o merge não pega|Dev-Conflitos-semanticos-o-que-o-merge-nao-pega]]
- **Feedback tardio** — problemas de integração só apareciam no fim da feature, quando já era caro corrigir
- **PRs gigantes** — branch longa gera PR grande, difícil de revisar de verdade (veja [[PR de vida curta (horas, não dias)|Dev-PR-de-vida-curta-horas-nao-dias]])
- **Falsa sensação de isolamento** — trabalhar isolado numa branch não protege ninguém; só adia o encontro com a realidade do resto do código

## O que fizemos no lugar

Adotamos [[Trunk-based|Dev-Trunk-based]]: commits pequenos, integrados direto na trunk, com [[Feature toggles|Dev-Feature-toggles]] para esconder trabalho incompleto. Quem estiver migrando um fluxo antigo, veja [[Migração: de feature branch para trunk|Dev-Migracao-de-feature-branch-para-trunk]].

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]
