# Ambientes (dev / staging / prod)

| Ambiente | Propósito | Quem usa |
|---|---|---|
| Dev/local | Desenvolvimento e teste individual, veja [[Setup do ambiente local\|Onboarding-Setup-do-ambiente-local]] | Cada dev na própria máquina |
| Staging/homologação | Validação próxima de produção antes de mudanças de maior risco | Time e QA, veja [[Homologação\|Dev-Homologacao]] |
| Produção | Ambiente real, usado por usuários de verdade | Todo mundo depende dele estar saudável |

## Como um commit chega a cada ambiente

Todo commit que passa no [[Pipeline CI/CD|Dev-Pipeline-CI-CD]] é automaticamente candidato a produção — não existe promoção manual demorada entre ambientes para o fluxo comum. Staging é usado pontualmente, não como etapa obrigatória de todo commit.

## Regra prática

Nenhum ambiente de staging deve divergir tanto de produção a ponto de "passar em staging" não significar nada. Se staging usa dados, configuração ou infraestrutura muito diferentes de produção, ele deixa de ser confiável como sinal.

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]
