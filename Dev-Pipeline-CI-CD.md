# Pipeline CI/CD

A automação que transforma o princípio de [[Integração contínua|Dev-Integracao-continua]] em algo que roda sozinho a cada commit.

## Estágios típicos

1. **Build** — compila/prepara o projeto
2. **Testes rápidos** — a base da [[Pirâmide de testes|Dev-Piramide-de-testes]], compõe o [[Build de dez minutos|Dev-Build-de-dez-minutos]]
3. **Análise estática** — lint, checagem de padrões (veja [[Padrões de código e convenções|Dev-Padroes-de-codigo-e-convencoes]])
4. **Checagem de segurança** — verificação de segredo vazado, dependências vulneráveis (veja [[Segurança e gestão de segredos|Dev-Seguranca-e-gestao-de-segredos]])
5. **Deploy** — se tudo passou, o commit já é candidato a ir para produção (veja [[Deploy|Dev-Deploy]])

## Princípios

- Pipeline vermelho bloqueia merge — sem exceção manual "só dessa vez"
- Cada estágio falha rápido: o mais barato e rápido roda primeiro
- O pipeline é código versionado, revisado como qualquer outro código
- Mudança no pipeline segue o mesmo cuidado de [[Code review|Dev-Code-review]] — um pipeline mal configurado pode dar falso verde

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]
