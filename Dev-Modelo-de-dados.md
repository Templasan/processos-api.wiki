# Modelo de dados

Estrutura das principais entidades do sistema e como se relacionam. Não precisa (nem deve) documentar cada tabela/campo em detalhe — o código e o schema já são a fonte de verdade para isso. O valor aqui é o panorama.

## O que incluir

- Entidades principais e o relacionamento entre elas (um diagrama entidade-relacionamento simplificado ajuda)
- Quais dados são sensíveis e exigem cuidado extra (veja [[Segurança e gestão de segredos|Dev-Seguranca-e-gestao-de-segredos]])
- Convenções de nomenclatura e padrões usados no schema

## Mudança de modelo de dado

Toda mudança de schema em produção segue [[Parallel change (expand / contract)|Dev-Parallel-change-expand-contract]] para não quebrar quem já depende do formato atual. Mudanças estruturais relevantes merecem registro em [[Decisões de arquitetura (ADRs)|Dev-Decisoes-de-arquitetura-ADRs]].

---

[[Voltar: arquitetura|Dev-arquitetura]] | [[Inicio|Home]]
