# Observabilidade e logs

Capacidade de entender o que o sistema está fazendo em produção sem precisar adivinhar. Fundamental para diagnosticar problemas rápido, principalmente durante um [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]].

## Pilares básicos

- **Logs** — eventos relevantes, estruturados (não texto livre difícil de filtrar), sem dado sensível exposto (veja [[Segurança e gestão de segredos|Dev-Seguranca-e-gestao-de-segredos]])
- **Métricas** — indicadores técnicos (latência, taxa de erro, throughput) monitorados continuamente
- **Alertas** — disparados automaticamente quando uma métrica sai do esperado, direcionados para quem pode agir

## Boas práticas

- Toda [[Feature toggle|Dev-Feature-toggles]] relevante deveria ser observável — saber quem está exposto a qual comportamento
- Erro capturado silenciosamente (sem log, sem métrica) é praticamente um erro que não existe, para efeito de diagnóstico
- Ao investigar um incidente, os logs e métricas do momento são evidência direta — mantenha retenção suficiente para isso, alimentando também a [[Investigação de incidente|Rastreabilidade-Investigacao-de-incidente]]

---

[[Voltar: arquitetura|Dev-arquitetura]] | [[Inicio|Home]]
