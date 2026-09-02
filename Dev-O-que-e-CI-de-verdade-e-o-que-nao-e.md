# O que é CI de verdade (e o que não é)

## CI de verdade é

- Todo mundo integrando na mesma branch principal, pelo menos uma vez por dia (veja [[Integrar na main todo dia|Dev-Integrar-na-main-todo-dia]])
- Cada integração disparando um [[Build auto-testável|Dev-Build-auto-testavel]] automaticamente
- Build ficando verde a maior parte do tempo, e sendo tratado como [[Build quebrado é prioridade zero|Dev-Build-quebrado-e-prioridade-zero]] quando quebra
- Feedback rápido — veja [[Build de dez minutos|Dev-Build-de-dez-minutos]]

## O que não é CI, mesmo que use uma ferramenta de CI

- **Ter um pipeline configurado** não é CI se as branches ficam dias sem integrar na main — é só automação de build isolado
- **Rodar testes só no PR** não é suficiente se o PR fica aberto por dias antes de mergear — o problema não é a ferramenta, é o atraso na integração
- **Branch por feature com merge no final** é o oposto do princípio de CI, mesmo com pipeline verde o tempo todo, porque adia justamente o momento em que os conflitos (inclusive os semânticos) aparecem

## Por que a distinção importa

O valor de CI vem de detectar problemas de integração cedo, quando são baratos de corrigir. Pipeline bonito sem integração frequente só empurra esse custo para mais tarde, quando fica mais caro.

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]
