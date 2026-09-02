# Segurança e gestão de segredos

## Segredos (senhas, chaves de API, tokens)

- Nunca commitados em texto plano no repositório, nem em histórico antigo
- Vivem em um gestor de segredos dedicado (cofre), nunca em `.env` versionado — apenas `.env.example` sem valores reais
- Acesso a segredos de produção é restrito e auditável, não compartilhado por chat
- O [[Pipeline CI/CD|Dev-Pipeline-CI-CD]] inclui checagem automática de segredo vazado em cada commit

## Se um segredo vazar

Revogar/rotacionar o segredo imediatamente é mais importante que remover do histórico do Git — um segredo exposto deve ser considerado comprometido mesmo depois de "apagado", porque cópias podem já ter sido feitas. Trate como incidente, com investigação de causa, semelhante a um [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]] crítico.

## No código

- Toda entrada externa (usuário, API de terceiros) é tratada como não confiável e validada
- Dependências são mantidas atualizadas; vulnerabilidades conhecidas não ficam paradas no backlog como "baixa prioridade" indefinidamente
- Revisão de segurança básica faz parte do [[Code review|Dev-Code-review]] normal, não é uma etapa separada e opcional

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]
