# Pré-requisitos técnicos

Trunk-based sem esses pilares vira instabilidade, não velocidade.

## O que precisa existir antes de migrar

- **[[Build auto-testável|Dev-Build-auto-testavel]]** funcionando de ponta a ponta, com [[Pipeline CI/CD|Dev-Pipeline-CI-CD]] disparando a cada commit
- **Cobertura de teste mínima viável** nas áreas mais críticas do sistema (não precisa ser 100%, mas precisa dar confiança real)
- **Mecanismo de [[Feature toggles|Dev-Feature-toggles]]** disponível — sem ele, é impossível integrar trabalho incompleto com segurança
- **Ambientes definidos** conforme [[Ambientes (dev / staging / prod)|Dev-Ambientes-dev-staging-prod]], para saber onde cada mudança pode ser validada
- **Acordo do time** sobre as [[Regras da main|Dev-Regras-da-main]] — migração técnica sem acordo de time vira caos

## Se algum pré-requisito não existe

Não espere ter tudo perfeito antes de começar — construa o pré-requisito que falta como parte da própria migração, priorizado como qualquer outro trabalho técnico (veja [[Gestão de dívida técnica|Dev-Gestao-de-divida-tecnica]]).

---

[[Voltar: Migração: de feature branch para trunk|Dev-Migracao-de-feature-branch-para-trunk]] | [[Inicio|Home]]
