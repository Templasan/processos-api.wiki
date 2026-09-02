# Regras de negócio vs. critério de aceite

Os dois são confundidos com frequência, mas respondem perguntas diferentes.

| | Regra de negócio | Critério de aceite |
|---|---|---|
| Pergunta que responde | Como o negócio funciona, em geral | Como saber se **esta história** está pronta |
| Escopo | Vale para o sistema todo, várias histórias | Vale só para a história em questão |
| Onde vive | Documentação de domínio, ADRs quando afeta arquitetura | Dentro da própria história |
| Exemplo | "Todo pedido acima de X valor precisa de aprovação extra" | "Dado um pedido de valor X, quando o usuário confirma, então o sistema exibe a tela de aprovação extra" |

## Por que separar importa

Regra de negócio que vaza para dentro de cada critério de aceite se torna inconsistente com o tempo — cada história registra a regra com uma redação levemente diferente. Prefira referenciar a regra de negócio (por link ou ID) e usar o critério de aceite só para descrever o comportamento específico daquela história.

---

[[Voltar: Escrita de história de usuário|Agil-Escrita-de-historia-de-usuario]] | [[Inicio|Home]]
