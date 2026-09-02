# Gestão de bugs e hotfix

## Bug comum

Entra no backlog como qualquer outra demanda, passa por [[Grooming de requisitos|Agil-Grooming-de-requisitos]] e [[Priorização do backlog|Agil-Priorizacao-do-backlog]] junto com o PO — a urgência é um fator de prioridade, não um motivo para pular o processo.

## Hotfix (bug crítico em produção)

1. Confirme que é realmente crítico (impacto real em produção, sem alternativa de contorno)
2. Se o comportamento problemático está atrás de uma [[Feature toggle|Dev-Feature-toggles]], desligar a toggle é geralmente mais rápido e seguro que corrigir e reimplantar
3. Se não há toggle, corrija com o menor commit possível, seguindo o [[Padrão de commit|Dev-Padrao-de-commit]], e passe por revisão — mesmo urgente, hotfix sem revisão nenhuma é como o problema piora
4. Depois do fix em produção, escreva o teste que faltava para pegar esse caso (veja [[Testes|Dev-Testes]])

## Depois do incidente

Todo hotfix relevante merece uma investigação de causa raiz, não só o conserto do sintoma — isso alimenta tanto a [[Retrospectiva|Agil-Retrospectiva]] quanto, quando aplicável, a [[Investigação de incidente|Rastreabilidade-Investigacao-de-incidente]].

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]
