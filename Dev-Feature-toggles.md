# Feature toggles

Uma chave que liga/desliga um comportamento em runtime, sem precisar de novo deploy. É a principal ferramenta que permite integrar código incompleto na trunk sem expor nada quebrado ao usuário — veja [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]].

## Tipos comuns

- **Release toggle** — esconde uma funcionalidade em desenvolvimento até estar pronta; de vida curta
- **Ops toggle** — liga/desliga algo por segurança operacional (ex.: desligar uma integração instável); pode viver mais tempo
- **Experiment toggle** — controla exposição parcial para teste A/B
- **Permission toggle** — controla acesso por tipo de usuário/plano

## Regra prática

Toggle é dívida técnica por definição — ela existe temporariamente. Toda release toggle deveria ter um plano claro de remoção assim que a funcionalidade estiver estável e 100% liberada; toggles esquecidas acumulam e tornam o código difícil de raciocinar. Trate a limpeza como parte de [[Gestão de dívida técnica|Dev-Gestao-de-divida-tecnica]].

---

[[Voltar: Trunk-based|Dev-Trunk-based]] | [[Inicio|Home]]
