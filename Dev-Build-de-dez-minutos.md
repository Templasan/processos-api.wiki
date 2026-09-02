# Build de dez minutos

Dez minutos é uma meta prática, não um número mágico: é aproximadamente o tempo que uma pessoa consegue esperar sem perder o contexto do que estava fazendo. Se o build demora mais que isso, as pessoas começam a integrar com menos frequência para evitar a espera — o que corrói a [[Integração contínua|Dev-Integracao-continua]] na raiz.

## Como manter o build rápido

- Testes unitários (a maioria, veja [[Pirâmide de testes|Dev-Piramide-de-testes]]) rodam em paralelo e não dependem de rede ou banco real
- Suítes mais lentas (integração ampla, ponta a ponta) rodam separadas, veja [[Suíte de commit vs. suíte noturna|Dev-Suite-de-commit-vs-suite-noturna]]
- Builds rodam em paralelo entre si quando possível, não em série
- Dependências de build são cacheadas entre execuções

## Se o build já passou de dez minutos

Trate como um problema real do time, não como estado normal. Identifique o gargalo (geralmente é um conjunto pequeno de testes lentos) e mova o que puder para a suíte noturna, sem perder cobertura do que precisa de feedback imediato.

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]
