# Branch by abstraction

Técnica para substituir um componente por outro (uma biblioteca, uma implementação, um serviço) sem precisar de uma branch de código isolada — o "branch" acontece através de uma camada de abstração, não do Git.

## Como funciona

1. Cria-se uma interface/abstração na frente da implementação atual
2. O código existente passa a usar a implementação através dessa interface (isso já pode ser integrado à trunk com segurança)
3. A nova implementação é desenvolvida atrás da mesma interface, incrementalmente, sem afetar produção
4. Quando a nova implementação está pronta, troca-se qual implementação a interface usa — muitas vezes via [[Feature toggles|Dev-Feature-toggles]]
5. Depois de validada, a implementação antiga e a abstração temporária são removidas

## Quando usar

Trocas grandes (biblioteca de terceiros, camada de persistência, integração externa) onde reescrever tudo de uma vez seria arriscado demais para um único commit. Complementa o [[Parallel change (expand / contract)|Dev-Parallel-change-expand-contract]], que resolve o mesmo tipo de problema quando o que muda é o formato do dado, não a implementação.

---

[[Voltar: Trunk-based|Dev-Trunk-based]] | [[Inicio|Home]]
