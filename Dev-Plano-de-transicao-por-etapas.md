# Plano de transição por etapas

Migração funciona melhor incremental do que como decreto de um dia para o outro.

## Etapas sugeridas

1. **Reduzir o tamanho das branches atuais** — antes de eliminar branch de feature, comece limitando o tempo de vida máximo aceito (ex.: 2-3 dias)
2. **Introduzir feature toggle nos casos mais simples** — escolher uma funcionalidade pequena para praticar o padrão, ver [[Feature toggles|Dev-Feature-toggles]]
3. **Reduzir para PR de vida curta** — aplicar [[PR de vida curta (horas, não dias)|Dev-PR-de-vida-curta-horas-nao-dias]] como meta do time
4. **Eliminar branch de feature para o caso comum** — passar a integrar direto na trunk, reservando [[Quando ainda cabe uma branch curta|Dev-Quando-ainda-cabe-uma-branch-curta]] para exceções
5. **Consolidar hábito** — revisitar [[Regras da main|Dev-Regras-da-main]] e ajustar o que não está funcionando

## Cuidado

Não pule etapas por pressão de prazo — migrar rápido demais, sem consolidar o hábito anterior, é a forma mais comum de o time voltar ao modelo antigo silenciosamente.

---

[[Voltar: Migração: de feature branch para trunk|Dev-Migracao-de-feature-branch-para-trunk]] | [[Inicio|Home]]
