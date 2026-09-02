# Deploy

Em um modelo trunk-based, deploy e release são coisas diferentes: **deploy** é colocar o código em produção; **release** é o momento em que o comportamento novo fica visível para o usuário (geralmente controlado por [[Feature toggles|Dev-Feature-toggles]]).

## Como funciona aqui

- Todo commit que passa no [[Pipeline CI/CD|Dev-Pipeline-CI-CD]] é candidato a deploy — não existe uma janela especial de "dia de deploy"
- Deploy frequente e pequeno reduz o risco de cada mudança individual
- Se algo específico ainda depende de janela ou aprovação manual, isso deveria ser exceção documentada, não regra

## Se algo dá errado

O primeiro recurso é desligar a [[Feature toggle|Dev-Feature-toggles]] relacionada, não reverter o deploy inteiro. Reversão de código só é necessária quando o problema não está isolado atrás de uma toggle — veja [[Build quebrado é prioridade zero|Dev-Build-quebrado-e-prioridade-zero]] e [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]].

---

[[Voltar: Etapas|Dev-Etapas]] | [[Inicio|Home]]
