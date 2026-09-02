# Diagnóstico do fluxo atual

Antes de mudar qualquer coisa, entenda onde o time está de fato — não onde acha que está.

## Perguntas para mapear o estado atual

- Quanto tempo, em média, uma branch de feature vive antes de ser mergeada?
- Quantos PRs abertos existem simultaneamente, e há quanto tempo cada um está esperando?
- Existe suíte de testes automatizada hoje? Ela roda em quanto tempo?
- Quantas vezes por semana o time enfrenta conflito de merge doloroso?
- O time já usa alguma forma de [[Feature toggles|Dev-Feature-toggles]]?

## Por que isso importa

O plano de migração muda dependendo da resposta. Um time sem nenhum teste automatizado precisa investir em [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]] antes de conseguir confiar em integração direta na trunk — pular essa etapa é a forma mais comum de a migração falhar.

---

[[Voltar: Migração: de feature branch para trunk|Dev-Migracao-de-feature-branch-para-trunk]] | [[Inicio|Home]]
