# Como fatiar uma história grande

Se uma história não cabe em um ciclo, o erro comum é cortá-la por camada técnica (ex.: "backend" e depois "frontend"). Isso quebra a regra de ser **valiosa** — nenhuma das fatias entrega algo usável sozinha.

## Estratégias melhores de corte

- **Por variação de regra de negócio** — implemente o caminho principal primeiro, casos especiais depois
- **Por operação** — criar, depois editar, depois excluir, em vez de tudo de uma vez
- **Por fluxo alternativo** — caminho feliz primeiro, tratamento de erro/exceção depois
- **Por segmento de dado** — um tipo de entrada/formato primeiro, os demais depois
- **Por plataforma** — web primeiro, mobile depois (se fizer sentido pro produto)

## Teste rápido

Cada fatia resultante ainda precisa, sozinha, ser demonstrável na [[Review / Demo|Agil-Review-Demo]] e passar pela [[Definition of Done|Agil-Definition-of-Done]]. Se uma fatia só faz sentido junto com outra, elas não foram cortadas corretamente — foram só divididas em tarefas técnicas disfarçadas de histórias.

---

[[Voltar: Escrita de história de usuário|Agil-Escrita-de-historia-de-usuario]] | [[Inicio|Home]]
