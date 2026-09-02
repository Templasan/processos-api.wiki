# Commits pequenos e frequentes

Um commit pequeno é mais fácil de revisar, mais fácil de reverter e reduz a chance de conflito com o trabalho de outra pessoa.

## Características de um bom commit

- Faz uma coisa só, descrita em uma frase
- Mantém o [[Build auto-testável|Dev-Build-auto-testavel]] passando — nunca deixa a trunk em estado quebrado
- É pequeno o suficiente para ser revisado em poucos minutos
- Segue o [[Padrão de commit|Dev-Padrao-de-commit]] na mensagem

## Como fatiar o trabalho em commits pequenos

Nem toda história de usuário vira um commit só. Estratégias comuns: separar mudança de estrutura de dado (expand) da mudança de comportamento (veja [[Parallel change (expand / contract)|Dev-Parallel-change-expand-contract]]), separar a criação de uma abstração nova do ponto que passa a usá-la (veja [[Branch by abstraction|Dev-Branch-by-abstraction]]), e esconder comportamento incompleto atrás de [[Feature toggles|Dev-Feature-toggles]].

---

[[Voltar: Trunk-based|Dev-Trunk-based]] | [[Inicio|Home]]
