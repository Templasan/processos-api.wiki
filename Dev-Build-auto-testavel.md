# Build auto-testável

Um build auto-testável roda sozinho, sem intervenção manual, e retorna um veredito claro: passou ou falhou. Se validar exige alguém clicando em telas manualmente, não é auto-testável — e não escala.

## Requisitos

- Todo commit dispara o build automaticamente no [[Pipeline CI/CD|Dev-Pipeline-CI-CD]]
- O build inclui os testes definidos na [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]]
- O resultado é binário e visível para o time inteiro — sem "passou mas com umas falhas que a gente ignora"
- Testes flaky (que falham aleatoriamente sem mudança real) são tratados como bug de prioridade alta, não silenciados

## Por que isso é a base de tudo

Sem build auto-testável, não existe [[Integração contínua|Dev-Integracao-continua]] de verdade — é impossível saber se um commit quebrou algo sem alguém validar manualmente, o que mata a velocidade de integrar todo dia.

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]
