# Suíte de commit vs. suíte noturna

Nem todo teste precisa (ou consegue) rodar dentro do orçamento do [[Build de dez minutos|Dev-Build-de-dez-minutos]]. Separar as suítes por frequência resolve esse conflito sem perder cobertura.

## Suíte de commit

Roda a cada push, faz parte do [[Pipeline CI/CD|Dev-Pipeline-CI-CD]] que bloqueia merge. Cobre a base da [[Pirâmide de testes|Dev-Piramide-de-testes]]: unitários e integração mais rápida. Precisa terminar dentro da meta de dez minutos.

## Suíte noturna

Roda em horário agendado (ou por gatilho manual), sem bloquear ninguém. Cobre testes mais lentos: E2E completo, testes de performance/carga, testes de compatibilidade mais amplos.

## O que fazer quando a suíte noturna quebra

Diferente do build de commit, quebra na suíte noturna não é [[Build quebrado é prioridade zero|Dev-Build-quebrado-e-prioridade-zero]] no sentido de travar todo mundo — mas precisa ser investigada no mesmo dia, antes que se acumule e vire ruído que o time aprende a ignorar.

---

[[Voltar: Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]] | [[Inicio|Home]]
