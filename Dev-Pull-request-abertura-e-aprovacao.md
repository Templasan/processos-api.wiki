# Pull request: abertura e aprovação

## Abrindo um PR

- Título curto e descritivo, seguindo o mesmo espírito do [[Padrão de commit|Dev-Padrao-de-commit]]
- Descrição explica o "porquê", não repete o diff
- Link para a história/requisito relacionado (veja [[Do commit ao PR|Rastreabilidade-Do-commit-ao-PR]])
- PR pequeno o suficiente para ser revisado em poucos minutos — veja [[PR de vida curta (horas, não dias)|Dev-PR-de-vida-curta-horas-nao-dias]]
- Pipeline de CI passando antes de pedir revisão (veja [[Pipeline CI/CD|Dev-Pipeline-CI-CD]])

## Aprovando um PR

- Pelo menos uma aprovação de outra pessoa antes de mergear, salvo os casos cobertos por [[Review pós-merge|Dev-Review-pos-merge]]
- Aprovação significa "eu revisei e confio nisso", não "não olhei mas não tenho objeção"
- Comentários bloqueantes precisam ser resolvidos antes do merge; sugestões não-bloqueantes podem virar item futuro

## Depois do merge

O PR é integrado direto na trunk (não fica acumulando outros commits em cima antes de mergear) e, se algo passar batido na revisão, a correção segue o mesmo fluxo de [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]].

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]
