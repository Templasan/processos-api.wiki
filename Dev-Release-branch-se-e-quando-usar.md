# Release branch: se e quando usar

Em trunk-based, o padrão é fazer deploy direto a partir da trunk, sem branch de release. Mas existem cenários legítimos onde uma branch de release, criada só no momento do corte, faz sentido.

## Quando considerar

- O produto precisa manter mais de uma versão em produção simultaneamente (ex.: biblioteca distribuída, aplicativo com versões que usuários não atualizam na hora)
- É necessário aplicar um hotfix numa versão já em produção sem incluir mudanças que já avançaram na trunk depois dela

## Como usar sem reintroduzir os problemas de feature branch

- A release branch é curta e existe só para estabilizar/hotfixar aquela versão específica — não recebe novo desenvolvimento
- Qualquer correção feita nela é trazida de volta (cherry-pick) para a trunk imediatamente
- Ela nasce a partir da trunk no momento do corte, não é uma branch de longa data que a trunk "vai alcançar depois"

## O que não fazer

Não usar release branch como substituto de [[Feature toggles|Dev-Feature-toggles]] para segurar funcionalidade incompleta — isso reintroduz exatamente os problemas descritos em [[Por que saímos de feature branch|Dev-Por-que-saimos-de-feature-branch]].

---

[[Voltar: Trunk-based|Dev-Trunk-based]] | [[Inicio|Home]]
