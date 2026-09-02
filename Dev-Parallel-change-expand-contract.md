# Parallel change (expand / contract)

Técnica para mudar um contrato (formato de dado, assinatura de função, schema de banco) em etapas seguras, sem quebrar quem ainda depende do formato antigo.

## As três etapas

1. **Expand** — adiciona o novo formato/campo ao lado do antigo, sem remover nada. Os dois convivem.
2. **Migrate** — atualiza os consumidores, um a um, para usar o novo formato. Cada mudança é um commit pequeno e seguro.
3. **Contract** — depois que nada mais depende do formato antigo, remove-o.

## Por que isso importa em trunk-based

Sem essa técnica, mudar um contrato de dado forçaria um "big bang": todo mundo que usa aquele dado precisaria mudar no mesmo commit, o que é exatamente o tipo de mudança grande e arriscada que [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]] tenta evitar.

## Exemplo

Renomear um campo `nome` para `nome_completo`: primeiro adiciona `nome_completo` mantendo `nome` (expand), migra os pontos de leitura/escrita um a um (migrate), e só depois remove `nome` (contract) — quando tiver certeza de que nada mais o usa.

---

[[Voltar: Trunk-based|Dev-Trunk-based]] | [[Inicio|Home]]
