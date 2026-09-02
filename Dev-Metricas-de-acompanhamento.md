# Métricas de acompanhamento

Compare estas métricas contra o [[Diagnóstico do fluxo atual|Dev-Diagnostico-do-fluxo-atual]] feito antes de começar, para saber se a migração está funcionando de verdade.

## O que acompanhar

- Tempo médio de vida de uma branch/PR até o merge
- Frequência de conflito de merge doloroso (deveria cair)
- Tempo do build/pipeline (deveria se manter dentro da meta de [[Build de dez minutos|Dev-Build-de-dez-minutos]])
- Frequência de trunk quebrada, veja [[Build quebrado é prioridade zero|Dev-Build-quebrado-e-prioridade-zero]]
- Quantidade de feature toggles ativas, e há quanto tempo (toggle esquecida é sinal de alerta, veja [[Feature toggles|Dev-Feature-toggles]])

## Como usar

Traga essas métricas para a [[Retrospectiva|Agil-Retrospectiva]] periodicamente durante a migração. Piora temporária em alguma métrica logo no início é esperada — o que importa é a tendência ao longo de várias semanas, não um único ponto fora da curva.

---

[[Voltar: Migração: de feature branch para trunk|Dev-Migracao-de-feature-branch-para-trunk]] | [[Inicio|Home]]
