# Gestão de dívida técnica

Dívida técnica é toda decisão que trocou qualidade/robustez por velocidade, de forma consciente ou não, e que vai cobrar juros (mais esforço no futuro) se não for paga.

## Fontes comuns

- [[Feature toggles|Dev-Feature-toggles]] esquecidas depois que a funcionalidade já estabilizou
- Atalho tomado sob pressão de prazo, sem o teste ou refatoração correspondente
- Código antigo que não segue mais os [[Padrões de código e convenções|Dev-Padroes-de-codigo-e-convencoes]] atuais
- Dependência desatualizada ou biblioteca sem manutenção

## Como gerenciar

- Toda dívida relevante entra no backlog como item visível, com contexto de por que existe — dívida invisível nunca é paga
- O PO prioriza junto com o resto do backlog (veja [[Priorização do backlog|Agil-Priorizacao-do-backlog]]) — dívida técnica não é "trabalho paralelo" isolado do fluxo normal
- Refatoração de escopo pequeno acontece continuamente, dentro do próprio trabalho do dia a dia, sem precisar virar item formal

## Regra prática

Dívida técnica não é sempre ruim — às vezes é a decisão certa para entregar valor rápido. O problema é dívida não registrada, que ninguém decidiu pagar porque ninguém sabe que ela existe.

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]
