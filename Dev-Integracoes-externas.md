# Integrações externas

Todo sistema/serviço de terceiros do qual o produto depende, ou que depende dele.

## Para cada integração, documentar

- Propósito — por que essa integração existe
- Direção — o sistema chama ela, ela chama o sistema, ou os dois
- Contrato — link para a documentação da API/protocolo usado
- O que acontece se ela cair — o sistema degrada graciosamente ou depende dela para funcionar
- Quem é o responsável/contato do lado externo, se aplicável

## Por que documentar isso importa

Integração externa é um dos pontos mais comuns de falha silenciosa e de mudança de contrato inesperada. Ter isso mapeado acelera diagnóstico durante um incidente e é insumo direto para [[Investigação de incidente|Rastreabilidade-Investigacao-de-incidente]]. Mudanças que afetam uma integração existente valem um [[ADR|Dev-Decisoes-de-arquitetura-ADRs]].

---

[[Voltar: arquitetura|Dev-arquitetura]] | [[Inicio|Home]]
