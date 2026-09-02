# Antipadrões comuns

- **História técnica disfarçada** — "Refatorar módulo X" sem nenhum valor perceptível ao usuário. Se for dívida técnica real, trate como tal em [[Gestão de dívida técnica|Dev-Gestao-de-divida-tecnica]], não force um formato de usuário artificial.
- **História gigante "guarda-chuva"** — tenta cobrir várias funcionalidades relacionadas de uma vez. Veja [[Como fatiar uma história grande|Agil-Como-fatiar-uma-historia-grande]].
- **Critério de aceite vago** — "deve funcionar corretamente" não é testável. Todo critério precisa de um Dado/Quando/Então concreto.
- **Solução já pré-definida no título** — "Criar endpoint POST /x" em vez de descrever o valor. Isso tira do Dev Team a liberdade de propor a melhor solução técnica.
- **"Para" ausente ou genérico** — sem motivo real, ninguém consegue questionar se a ação pedida é mesmo a certa.
- **Regra de negócio duplicada em várias histórias** — se a mesma regra aparece reescrita (e levemente diferente) em histórias distintas, ela deveria estar documentada uma única vez e apenas referenciada.
- **Dependência escondida** — história que não menciona depender de outra, e só isso aparece no meio da sprint, travando o time.

---

[[Voltar: Escrita de história de usuário|Agil-Escrita-de-historia-de-usuario]] | [[Inicio|Home]]
