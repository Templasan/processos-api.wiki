<!-- FILE: Home.md -->

# Wiki de Engenharia

Indice geral. Use a barra lateral para navegar.


## [[Onboarding|Onboarding]]

- [[Boas-vindas e visão do produto|Onboarding-Boas-vindas-e-visao-do-produto]]
- [[Acessos e ferramentas|Onboarding-Acessos-e-ferramentas]]
- [[Setup do ambiente local|Onboarding-Setup-do-ambiente-local]]
- [[Primeira tarefa: passo a passo|Onboarding-Primeira-tarefa-passo-a-passo]]
- [[Quem é quem no time|Onboarding-Quem-e-quem-no-time]]
- [[Glossário e siglas|Onboarding-Glossario-e-siglas]]

## [[Metodologia ágil|Metodologia-agil]]

- [[Papéis e responsabilidades|Agil-Papeis-e-responsabilidades]]
- [[Cerimônias|Agil-Cerimonias]]
- [[Fluxo agil|Agil-Fluxo-agil]]
- [[Métricas e indicadores|Agil-Metricas-e-indicadores]]

## [[Processos de desenvolvimento|Processos-de-desenvolvimento]]

- [[Etapas|Dev-Etapas]]
- [[Processos|Dev-Processos]]
- [[arquitetura|Dev-arquitetura]]

## [[Rastreabilidade de requisitos|Rastreabilidade-de-requisitos]]

- [[Por que rastrear|Rastreabilidade-Por-que-rastrear]]
- [[Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]]
- [[Identificadores e nomenclatura|Rastreabilidade-Identificadores-e-nomenclatura]]
- [[Matriz de rastreabilidade|Rastreabilidade-Matriz-de-rastreabilidade]]
- [[Ferramentas e automação|Rastreabilidade-Ferramentas-e-automacao]]
- [[Rastreabilidade sob trunk-based|Rastreabilidade-Rastreabilidade-sob-trunk-based]]
- [[Verificação e auditoria|Rastreabilidade-Verificacao-e-auditoria]]

<!-- END FILE -->

<!-- FILE: Onboarding.md -->

# Onboarding

Este bloco reúne tudo que uma pessoa nova no time precisa para se situar: contexto do produto, acessos, ambiente local e a primeira tarefa. Se você acabou de entrar, comece por aqui.

O objetivo é que, ao final das primeiras semanas, você já tenha contexto suficiente para contribuir com autonomia — sem precisar interromper o time a cada passo.

## Checklist das primeiras semanas

- [ ] Ler [[Boas-vindas e visão do produto|Onboarding-Boas-vindas-e-visao-do-produto]]
- [ ] Configurar [[Acessos e ferramentas|Onboarding-Acessos-e-ferramentas]]
- [ ] Fazer o [[Setup do ambiente local|Onboarding-Setup-do-ambiente-local]]
- [ ] Conhecer [[Quem é quem no time|Onboarding-Quem-e-quem-no-time]]
- [ ] Ler o [[Glossário e siglas|Onboarding-Glossario-e-siglas]]
- [ ] Pegar a [[Primeira tarefa: passo a passo|Onboarding-Primeira-tarefa-passo-a-passo]]

---

[[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Onboarding-Boas-vindas-e-visao-do-produto.md -->

# Boas-vindas e visão do produto

Seja bem-vindo(a) ao time. Este espaço existe para te dar contexto rápido sobre o que estamos construindo e por quê, antes de você mergulhar em código.

## O que você precisa entender nos primeiros dias

- **Qual problema o produto resolve** — pergunte ao seu onboarding buddy ou ao PO qual é a dor do usuário final que o time ataca.
- **Quem são os usuários** — perfil de quem usa o produto no dia a dia.
- **Como o time está organizado** — squads, áreas de domínio, dependências entre times.
- **Onde fica a documentação viva** — repositórios, ADRs (veja [[Decisões de arquitetura (ADRs)|Dev-Decisoes-de-arquitetura-ADRs]]), roadmap.

## Sugestão de primeira semana

Não tente entender o sistema inteiro de uma vez. Escolha uma funcionalidade pequena e já existente, e siga o rastro completo: como ela nasceu como requisito, como virou código (commit/PR) e como chegou em produção. Isso te dá uma amostra de todo o fluxo descrito em [[Processos de desenvolvimento|Processos-de-desenvolvimento]].

---

[[Voltar: Onboarding|Onboarding]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Onboarding-Acessos-e-ferramentas.md -->

# Acessos e ferramentas

Lista do que costuma ser necessário liberar para uma pessoa nova. Ajuste conforme as ferramentas reais do seu time.

## Checklist de acessos

- [ ] Repositório(s) de código (leitura e escrita)
- [ ] Board de gestão do time (Jira, Azure Boards, Trello, etc.)
- [ ] Pipeline de CI/CD
- [ ] Ambiente de staging/homologação
- [ ] Ferramenta de comunicação do time (Slack, Teams)
- [ ] Gestor de segredos / cofre de credenciais
- [ ] Documentação e wiki (você já está aqui)
- [ ] VPN, se aplicável

## Ferramentas locais

- [ ] Editor/IDE padrão do time e extensões recomendadas
- [ ] Cliente Git configurado com chave SSH/token
- [ ] Runtime e gerenciador de pacotes da stack do projeto
- [ ] Docker (ou equivalente), se o projeto depender de containers

Quem não tiver algum desses acessos após o primeiro dia deve avisar o onboarding buddy ou o líder técnico — não espere "descobrir" que falta algo no meio de uma tarefa.

---

[[Voltar: Onboarding|Onboarding]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Onboarding-Setup-do-ambiente-local.md -->

# Setup do ambiente local

Passo a passo genérico para deixar o ambiente pronto. Substitua os comandos pelos específicos da stack do projeto.

## Passos

1. Clone o repositório principal.
2. Instale as dependências do projeto (gerenciador de pacotes da stack).
3. Copie o arquivo de variáveis de ambiente de exemplo (`.env.example` → `.env`) e preencha os valores locais.
4. Suba as dependências de infraestrutura local (banco de dados, filas, cache) via Docker Compose, se existir.
5. Rode as migrations/seeds do banco, se aplicável.
6. Rode a suíte de testes local para validar que o ambiente está íntegro — veja [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]].
7. Suba a aplicação localmente e confirme que ela responde.

## Se algo quebrar

Antes de perder tempo sozinho, confira se o problema já foi relatado por outra pessoa do time recentemente — ambientes locais costumam ter os mesmos dois ou três problemas recorrentes. Se não encontrar nada, documente o erro e peça ajuda; depois, considere atualizar esta página com a solução para a próxima pessoa.

---

[[Voltar: Onboarding|Onboarding]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Onboarding-Primeira-tarefa-passo-a-passo.md -->

# Primeira tarefa: passo a passo

A primeira tarefa tem um objetivo diferente das demais: não é entregar valor rápido, é validar que você consegue percorrer o fluxo completo do time sozinho(a).

## Como escolher

Prefira uma tarefa pequena, de baixo risco e bem definida — um bug simples ou um ajuste isolado. Evite pegar algo que dependa de decisões de arquitetura ainda não tomadas.

## Passo a passo

1. Pegue a tarefa no board e mova para "em andamento" (veja [[Fluxo agil|Agil-Fluxo-agil]]).
2. Leia a história e os critérios de aceite. Se algo não estiver claro, pergunte — não assuma.
3. Faça um commit pequeno na trunk seguindo o [[Padrão de commit|Dev-Padrao-de-commit]].
4. Abra o PR seguindo [[Pull request: abertura e aprovação|Dev-Pull-request-abertura-e-aprovacao]].
5. Passe pelo [[Code review|Dev-Code-review]] e ajuste o que for pedido.
6. Acompanhe o deploy até produção (ou até o ambiente combinado) e confirme que o comportamento esperado aconteceu.

## O que você deve sair sabendo fazer

Ao final dessa tarefa você deve saber, sem ajuda: rodar o ambiente local, criar um commit, abrir um PR e acompanhar o pipeline de CI. Se algum desses passos ainda for confuso, converse com seu onboarding buddy antes de pegar a próxima tarefa.

---

[[Voltar: Onboarding|Onboarding]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Onboarding-Quem-e-quem-no-time.md -->

# Quem é quem no time

Mapa de papéis para você saber a quem recorrer. Preencha com os nomes reais do seu time.

| Papel | Responsabilidade | Quando procurar |
|---|---|---|
| Product Owner (PO) | Prioriza o backlog, define critérios de aceite | Dúvida sobre requisito ou prioridade |
| Master / facilitador ágil | Remove impedimentos, facilita cerimônias | Bloqueio de processo, conflito de time |
| Dev Team | Implementa e revisa código | Dúvida técnica, pair programming |
| QA | Estratégia de teste e qualidade | Dúvida sobre cobertura, critérios de teste |
| Stakeholders | Recebem/validam o que é entregue | Contexto de negócio, validação de entrega |
| Onboarding buddy | Acompanha você nas primeiras semanas | Qualquer dúvida — comece por aqui |

Veja também [[Papéis e responsabilidades|Agil-Papeis-e-responsabilidades]] para a descrição detalhada de cada papel dentro das cerimônias ágeis.

---

[[Voltar: Onboarding|Onboarding]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Onboarding-Glossario-e-siglas.md -->

# Glossário e siglas

Termos e siglas usados no dia a dia do time.

| Termo | Significado |
|---|---|
| CI | Integração Contínua — veja [[Integração contínua|Dev-Integracao-continua]] |
| CD | Entrega/Deploy Contínuo |
| PO | Product Owner |
| PR | Pull Request |
| DoR | Definition of Ready |
| DoD | Definition of Done |
| ADR | Architecture Decision Record |
| Trunk | Branch principal única, base do [[Trunk-based|Dev-Trunk-based]] |
| Feature toggle | Chave que liga/desliga uma funcionalidade em runtime sem depender de branch |
| Sprint | Ciclo curto e fixo de trabalho dentro da metodologia ágil |
| Backlog | Lista priorizada de itens de trabalho pendentes |

Encontrou uma sigla usada no time que não está aqui? Adicione uma linha — este glossário só é útil se for mantido atualizado.

---

[[Voltar: Onboarding|Onboarding]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Metodologia-agil.md -->

# Metodologia ágil

Como o time organiza o trabalho: papéis, cerimônias, o fluxo que uma demanda percorre do backlog até "pronto", e as métricas que usamos para enxergar como estamos indo.

Isso é complementar ao [[Processos de desenvolvimento|Processos-de-desenvolvimento]]: a metodologia ágil governa **o que** fazer e **em que ordem**; os processos de desenvolvimento governam **como** o código chega em produção.

## Nesta seção

- [[Papéis e responsabilidades|Agil-Papeis-e-responsabilidades]] — quem faz o quê
- [[Cerimônias|Agil-Cerimonias]] — os rituais recorrentes do time
- [[Fluxo agil|Agil-Fluxo-agil]] — da ideia à história pronta pra dev
- [[Métricas e indicadores|Agil-Metricas-e-indicadores]] — como medimos o próprio processo

---

[[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Papeis-e-responsabilidades.md -->

# Papéis e responsabilidades

Papel não é cargo — é responsabilidade dentro do fluxo de trabalho. A mesma pessoa pode acumular mais de um papel em times pequenos, mas os limites de responsabilidade abaixo continuam valendo.

- [[PO|Agil-PO]] — dono do backlog e da priorização
- [[MASTER|Agil-MASTER]] — facilitador do processo ágil
- [[Dev Team|Agil-Dev-Team]] — quem projeta, implementa e revisa
- [[Stakeholders|Agil-Stakeholders]] — quem recebe e valida o valor entregue
- [[QA|Agil-QA]] — estratégia e garantia de qualidade

---

[[Voltar: Metodologia ágil|Metodologia-agil]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-PO.md -->

# PO

O Product Owner é responsável por maximizar o valor entregue pelo time. Não é "quem manda no time", é quem decide **o quê** e **em que ordem** o time entrega.

## Responsabilidades

- Manter o backlog priorizado e visível para todo o time
- Escrever e refinar histórias de usuário junto com o time (veja [[Escrita de história de usuário|Agil-Escrita-de-historia-de-usuario]])
- Definir e validar critérios de aceite
- Garantir que a [[Definition of Ready|Agil-Definition-of-Ready]] seja respeitada antes de uma história entrar em desenvolvimento
- Aceitar (ou rejeitar, com justificativa) o que é entregue em cada [[Review / Demo|Agil-Review-Demo]]
- Ser o ponto de contato entre o time e os [[Stakeholders|Agil-Stakeholders]]

## O que não é papel do PO

Definir *como* implementar tecnicamente, ou microgerenciar a forma como o Dev Team organiza o próprio trabalho — isso é responsabilidade do [[Dev Team|Agil-Dev-Team]].

---

[[Voltar: Papéis e responsabilidades|Agil-Papeis-e-responsabilidades]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-MASTER.md -->

# MASTER

Facilitador do processo ágil. O nome comum no mercado é Scrum Master, mas o papel aqui é mais amplo: garantir que o time consiga trabalhar bem, independente do framework específico usado.

## Responsabilidades

- Facilitar as [[Cerimônias|Agil-Cerimonias]] (Planning, Daily, Review, Retrospectiva, Refinamento)
- Identificar e remover impedimentos que travam o time
- Proteger o time de interrupções e mudanças de prioridade fora de hora
- Acompanhar as [[Métricas e indicadores|Agil-Metricas-e-indicadores]] e trazer à tona quando algo está fora do padrão
- Ajudar o time a evoluir o próprio processo — nenhum processo é definitivo

## O que não é papel do MASTER

Não é gerente do time nem define prioridade de backlog (isso é do [[PO|Agil-PO]]), e não toma decisões técnicas (isso é do [[Dev Team|Agil-Dev-Team]]).

---

[[Voltar: Papéis e responsabilidades|Agil-Papeis-e-responsabilidades]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Dev-Team.md -->

# Dev Team

Time multidisciplinar responsável por transformar história de usuário em software funcionando em produção — do design técnico ao deploy.

## Responsabilidades

- Estimar e planejar o próprio trabalho junto ao PO (veja [[Estimativa e pontuação|Agil-Estimativa-e-pontuacao]])
- Decidir *como* implementar cada história
- Seguir os [[Processos de desenvolvimento|Processos-de-desenvolvimento]] do time: trunk-based, CI, code review, testes
- Manter a qualidade técnica e a saúde do código no longo prazo, inclusive gerindo [[Gestão de dívida técnica|Dev-Gestao-de-divida-tecnica]]
- Participar ativamente das [[Cerimônias|Agil-Cerimonias]], não só como ouvinte

## Autonomia esperada

O Dev Team não espera aprovação técnica de fora para tomar decisões de implementação. Decisões maiores de arquitetura são registradas como [[Decisões de arquitetura (ADRs)|Dev-Decisoes-de-arquitetura-ADRs]] para ficarem visíveis e revisáveis pelo time inteiro.

---

[[Voltar: Papéis e responsabilidades|Agil-Papeis-e-responsabilidades]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Stakeholders.md -->

# Stakeholders

Pessoas ou áreas que têm interesse direto no que o time entrega, mas não fazem parte do dia a dia de execução: liderança, outras áreas de negócio, clientes-chave.

## O que se espera dos stakeholders

- Participar das [[Review / Demo|Agil-Review-Demo]] para dar feedback sobre o que foi entregue
- Trazer contexto de negócio quando solicitado no [[Grooming de requisitos|Agil-Grooming-de-requisitos]]
- Direcionar pedidos de priorização ao [[PO|Agil-PO]], não diretamente ao Dev Team

## Por que esse limite existe

Pedidos e mudanças de prioridade que chegam direto ao Dev Team, sem passar pelo PO, quebram o planejamento do time e tendem a gerar retrabalho. Centralizar no PO mantém o backlog como fonte única de verdade sobre prioridade.

---

[[Voltar: Papéis e responsabilidades|Agil-Papeis-e-responsabilidades]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-QA.md -->

# QA

Responsável pela estratégia de qualidade do time — não pelo "achar bugs no final", e sim por garantir que qualidade seja parte do processo desde o início.

## Responsabilidades

- Ajudar a definir critérios de aceite testáveis junto com o PO e o Dev Team
- Definir e manter a [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]]
- Garantir que a [[Definition of Done|Agil-Definition-of-Done]] inclua critérios reais de qualidade, não só "funciona na minha máquina"
- Participar da [[Homologação|Dev-Homologacao]] antes de releases mais sensíveis
- Investigar causa raiz em conjunto com o time na [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]]

## Qualidade é responsabilidade de todos

Em um fluxo trunk-based, QA não é um portão único no fim do pipeline — a maior parte da qualidade é garantida pelos próprios devs, com testes automatizados rodando a cada commit. O papel de QA é desenhar essa rede de proteção, não ser o único ponto de checagem manual.

---

[[Voltar: Papéis e responsabilidades|Agil-Papeis-e-responsabilidades]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Cerimonias.md -->

# Cerimônias

Os rituais recorrentes que mantêm o time alinhado. Cada um tem um objetivo específico — misturar objetivos numa mesma reunião é o jeito mais rápido de fazer todas elas ficarem ruins.

| Cerimônia | Frequência | Objetivo |
|---|---|---|
| [[Planning\|Agil-Planning]] | Início do ciclo/sprint | Definir o que entra no ciclo |
| [[Daily\|Agil-Daily]] | Diária | Sincronizar o time, expor impedimentos |
| [[Review / Demo\|Agil-Review-Demo]] | Fim do ciclo | Mostrar o que foi entregue, coletar feedback |
| [[Retrospectiva\|Agil-Retrospectiva]] | Fim do ciclo | Melhorar o próprio processo |
| [[Refinamento\|Agil-Refinamento]] | Contínuo/semanal | Preparar histórias futuras para entrarem no Planning |

---

[[Voltar: Metodologia ágil|Metodologia-agil]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Planning.md -->

# Planning

Reunião no início do ciclo onde o time decide o que vai atacar. Não é onde se escreve história do zero — histórias que chegam aqui já deveriam ter passado pelo [[Refinamento|Agil-Refinamento]].

## O que acontece

1. PO apresenta o backlog priorizado
2. Time revisa as histórias no topo, tira dúvidas finais
3. Time confirma que cada história atende a [[Definition of Ready|Agil-Definition-of-Ready]]
4. Time estima/reafirma o esforço (veja [[Estimativa e pontuação|Agil-Estimativa-e-pontuacao]])
5. Time define o que cabe no ciclo, considerando capacidade real (férias, plantões, dívida técnica em andamento)

## Sinal de alerta

Se o Planning está demorando horas discutindo o que uma história significa, o problema não é o Planning — é que o [[Grooming de requisitos|Agil-Grooming-de-requisitos]] e o Refinamento não fizeram o trabalho antes.

---

[[Voltar: Cerimônias|Agil-Cerimonias]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Daily.md -->

# Daily

Sincronização curta e diária do time. Objetivo é expor impedimentos e alinhar o que está em andamento — não é status report para gestão.

## Formato sugerido

Timebox de 15 minutos. Cada pessoa responde:

- O que eu terminei desde a última daily?
- O que eu vou fazer até a próxima?
- Tem algo me travando?

## Regras práticas

- Discussão técnica profunda não acontece na daily — quem precisar aprofundar, marca conversa separada logo depois
- Impedimento levantado na daily é responsabilidade do [[MASTER|Agil-MASTER]] acompanhar até resolver
- Daily não substitui comunicação assíncrona ao longo do dia

---

[[Voltar: Cerimônias|Agil-Cerimonias]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Review-Demo.md -->

# Review / Demo

Momento em que o time mostra o que foi entregue no ciclo para os [[Stakeholders|Agil-Stakeholders]] e coleta feedback real, com o sistema funcionando — não slides.

## O que acontece

1. Dev Team demonstra cada história concluída, idealmente no ambiente real (não localhost)
2. Stakeholders dão feedback direto
3. PO decide, junto ao time, se cada item entregue atende ao que foi combinado
4. Itens que não ficaram prontos voltam para o backlog — não "quase prontos" contam como entregues

## Por que importa

É o principal ponto de validação de que o time está construindo a coisa certa, não só construindo certo. Alimenta diretamente o próximo [[Grooming de requisitos|Agil-Grooming-de-requisitos]].

---

[[Voltar: Cerimônias|Agil-Cerimonias]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Retrospectiva.md -->

# Retrospectiva

Onde o time olha para o próprio processo — não para o produto — e decide o que muda para o próximo ciclo.

## Formato sugerido

- O que funcionou bem e deve continuar?
- O que não funcionou e deve parar?
- O que vale tentar no próximo ciclo?

## Regras práticas

- Foco em processo e colaboração, não em apontar pessoas
- Toda retrospectiva termina com no máximo 2-3 ações concretas, com dono e prazo — retrospectiva sem ação vira desabafo recorrente
- As ações entram no próprio backlog do time, senão competem com trabalho "de verdade" e nunca acontecem
- Revisar rapidamente as ações da retrospectiva anterior antes de levantar novas

---

[[Voltar: Cerimônias|Agil-Cerimonias]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Refinamento.md -->

# Refinamento

Trabalho contínuo de preparar histórias futuras para que o [[Planning|Agil-Planning]] seja rápido. É onde o time realmente entende o que vai construir, antes de comprometer prazo.

## O que acontece

- PO traz itens do topo do backlog ainda não detalhados
- Time discute a história, questiona premissas, identifica riscos técnicos
- Critérios de aceite são escritos ou revisados junto com o [[QA|Agil-QA]]
- História é quebrada se estiver grande demais (veja [[Como fatiar uma história grande|Agil-Como-fatiar-uma-historia-grande]])
- Ao final, a história deve atender a [[Definition of Ready|Agil-Definition-of-Ready]]

## Por que separar do Planning

Discutir e entender uma história consome tempo. Fazer isso durante o Planning trava o time inteiro esperando; fazer antes, em refinamento contínuo, mantém o Planning objetivo e curto.

---

[[Voltar: Cerimônias|Agil-Cerimonias]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Fluxo-agil.md -->

# Fluxo agil

O caminho que uma ideia percorre até virar uma história pronta para entrar em desenvolvimento.

```
Ideia / demanda bruta
  → Grooming de requisitos
  → Escrita de história de usuário
  → Critérios de aceite
  → Estimativa e pontuação
  → Priorização do backlog
  → Definition of Ready (entra no Planning)
  → ... desenvolvimento ...
  → Definition of Done (considerada pronta)
```

## Nesta seção

- [[Grooming de requisitos|Agil-Grooming-de-requisitos]]
- [[Escrita de história de usuário|Agil-Escrita-de-historia-de-usuario]]
- [[Critérios de aceite|Agil-Criterios-de-aceite]]
- [[Estimativa e pontuação|Agil-Estimativa-e-pontuacao]]
- [[Priorização do backlog|Agil-Priorizacao-do-backlog]]
- [[Definition of Ready|Agil-Definition-of-Ready]]
- [[Definition of Done|Agil-Definition-of-Done]]

---

[[Voltar: Metodologia ágil|Metodologia-agil]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Grooming-de-requisitos.md -->

# Grooming de requisitos

Primeiro contato do time com uma demanda ainda bruta — antes dela virar história de usuário. Aqui o objetivo é entender o problema, não já desenhar a solução.

## O que acontece

- PO traz a demanda como veio (pedido de stakeholder, dado de suporte, métrica fora do esperado)
- Time faz perguntas para entender o problema real por trás do pedido
- Identifica-se se a demanda é, na verdade, várias histórias diferentes
- Avalia-se se há dependência técnica ou de outro time que precisa ser resolvida antes

## Saída esperada

Uma ou mais demandas com escopo entendido o suficiente para virarem histórias de usuário no passo seguinte ([[Escrita de história de usuário|Agil-Escrita-de-historia-de-usuario]]). Grooming não produz história pronta — produz clareza sobre o que precisa ser escrito.

---

[[Voltar: Fluxo agil|Agil-Fluxo-agil]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Escrita-de-historia-de-usuario.md -->

# Escrita de história de usuário

Uma história de usuário descreve valor do ponto de vista de quem usa, não uma lista de tarefas técnicas. Ela é o contrato de entendimento entre PO, Dev Team e QA sobre o que precisa ser construído.

## Boa história segue INVEST

- **I**ndependente — não depende de outra história para ser entregue
- **N**egociável — é ponto de partida para conversa, não especificação fechada
- **V**aliosa — entrega valor perceptível para o usuário ou negócio
- **E**stimável — o time consegue dar uma estimativa razoável
- **S**mall (pequena) — cabe em um ciclo, veja [[Como fatiar uma história grande|Agil-Como-fatiar-uma-historia-grande]]
- **T**estável — dá para escrever critério de aceite objetivo

## Nesta seção

- [[Estrutura padrão|Agil-Estrutura-padrao]]
- [[Como fatiar uma história grande|Agil-Como-fatiar-uma-historia-grande]]
- [[Regras de negócio vs. critério de aceite|Agil-Regras-de-negocio-vs-criterio-de-aceite]]
- [[Anexos e evidências (mockup, print, link)|Agil-Anexos-e-evidencias-mockup-print-link]]
- [[Exemplos comentados: boa e ruim|Agil-Exemplos-comentados-boa-e-ruim]]
- [[Antipadrões comuns|Agil-Antipadroes-comuns]]
- [[Checklist antes de mandar pro refinamento|Agil-Checklist-antes-de-mandar-pro-refinamento]]

---

[[Voltar: Fluxo agil|Agil-Fluxo-agil]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Estrutura-padrao.md -->

# Estrutura padrão

## Título da história

Frase curta, no imperativo, que resume a entrega. Ex.: "Permitir exportação de relatório em CSV".

## Corpo

```
Como [persona/tipo de usuário]
Quero [ação/funcionalidade]
Para [benefício/motivo]
```

O "para" é a parte mais importante e a mais esquecida. Sem o motivo, é fácil implementar a ação errada — o motivo é o que permite ao Dev Team propor uma solução melhor quando a ação pedida não é a ideal.

## Critérios de aceite

Escritos no formato Dado/Quando/Então:

```
Dado [contexto/estado inicial]
Quando [ação realizada]
Então [resultado esperado]
```

Veja [[Critérios de aceite|Agil-Criterios-de-aceite]] para mais detalhes e [[Regras de negócio vs. critério de aceite|Agil-Regras-de-negocio-vs-criterio-de-aceite]] para não confundir os dois.

---

[[Voltar: Escrita de história de usuário|Agil-Escrita-de-historia-de-usuario]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Como-fatiar-uma-historia-grande.md -->

# Como fatiar uma história grande

Se uma história não cabe em um ciclo, o erro comum é cortá-la por camada técnica (ex.: "backend" e depois "frontend"). Isso quebra a regra de ser **valiosa** — nenhuma das fatias entrega algo usável sozinha.

## Estratégias melhores de corte

- **Por variação de regra de negócio** — implemente o caminho principal primeiro, casos especiais depois
- **Por operação** — criar, depois editar, depois excluir, em vez de tudo de uma vez
- **Por fluxo alternativo** — caminho feliz primeiro, tratamento de erro/exceção depois
- **Por segmento de dado** — um tipo de entrada/formato primeiro, os demais depois
- **Por plataforma** — web primeiro, mobile depois (se fizer sentido pro produto)

## Teste rápido

Cada fatia resultante ainda precisa, sozinha, ser demonstrável na [[Review / Demo|Agil-Review-Demo]] e passar pela [[Definition of Done|Agil-Definition-of-Done]]. Se uma fatia só faz sentido junto com outra, elas não foram cortadas corretamente — foram só divididas em tarefas técnicas disfarçadas de histórias.

---

[[Voltar: Escrita de história de usuário|Agil-Escrita-de-historia-de-usuario]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Regras-de-negocio-vs-criterio-de-aceite.md -->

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

<!-- END FILE -->

<!-- FILE: Agil-Anexos-e-evidencias-mockup-print-link.md -->

# Anexos e evidências (mockup, print, link)

Texto sozinho raramente é suficiente para eliminar ambiguidade. Toda história que envolve interface, integração externa ou comportamento visual deve vir com evidência anexada.

## O que anexar, conforme o caso

- **Mudança de interface** — mockup ou wireframe, mesmo que rascunhado
- **Bug reportado** — print ou vídeo do problema acontecendo, mais o passo a passo para reproduzir
- **Integração externa** — link para a documentação da API/contrato usado
- **Referência de negócio** — link para o ticket original, e-mail ou conversa que originou o pedido

## Regra prática

Anexo não substitui o critério de aceite escrito — complementa. Um mockup mostra o "como parece", o critério de aceite descreve o "como se comporta". Depois que a história é implementada, mantenha o anexo original: ele documenta a intenção no momento da decisão, útil para [[Rastreabilidade de requisitos|Rastreabilidade-de-requisitos]].

---

[[Voltar: Escrita de história de usuário|Agil-Escrita-de-historia-de-usuario]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Exemplos-comentados-boa-e-ruim.md -->

# Exemplos comentados: boa e ruim

## Exemplo ruim

> **Título:** Ajustar tela de login
>
> Arrumar o login que está com problema, o time de suporte reclamou.

Problemas: não diz qual é o problema, não tem persona, não tem "para quê", não tem critério de aceite testável. Impossível estimar ou revisar com confiança.

## Exemplo bom

> **Título:** Exibir mensagem de erro específica ao falhar login por senha incorreta
>
> **Como** usuário cadastrado
> **Quero** ver uma mensagem clara quando erro minha senha
> **Para** entender o que fazer, em vez de só ver "erro genérico"
>
> **Critérios de aceite:**
> - Dado um usuário cadastrado, quando ele digita e-mail correto e senha incorreta, então o sistema exibe "Senha incorreta. Tente novamente."
> - Dado um usuário cadastrado, quando ele erra a senha 5 vezes seguidas, então o sistema bloqueia novas tentativas por 15 minutos e exibe aviso disso.
>
> **Anexo:** print do erro genérico atual + link do chamado de suporte original

## O que muda

A versão boa tem escopo claro, motivo explícito, e critérios testáveis o bastante para o QA escrever caso de teste sem precisar perguntar nada a mais.

---

[[Voltar: Escrita de história de usuário|Agil-Escrita-de-historia-de-usuario]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Antipadroes-comuns.md -->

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

<!-- END FILE -->

<!-- FILE: Agil-Checklist-antes-de-mandar-pro-refinamento.md -->

# Checklist antes de mandar pro refinamento

Antes de colocar uma história na fila de [[Refinamento|Agil-Refinamento]], confirme:

- [ ] Título curto e no formato "Como / Quero / Para" preenchido
- [ ] O "para" descreve motivo real, não repete a ação
- [ ] Tem pelo menos um critério de aceite no formato Dado/Quando/Então
- [ ] Não mistura regra de negócio geral dentro do critério de aceite (veja [[Regras de negócio vs. critério de aceite|Agil-Regras-de-negocio-vs-criterio-de-aceite]])
- [ ] Anexos relevantes estão linkados (mockup, print, referência) — veja [[Anexos e evidências (mockup, print, link)|Agil-Anexos-e-evidencias-mockup-print-link]]
- [ ] Parece cumprir INVEST — em especial, parece pequena o suficiente para um ciclo
- [ ] Dependências conhecidas estão explicitadas
- [ ] Não caiu em nenhum dos [[Antipadrões comuns|Agil-Antipadroes-comuns]]

Se algum item não estiver marcado, a história provavelmente vai gerar mais perguntas do que respostas no refinamento — vale ajustar antes.

---

[[Voltar: Escrita de história de usuário|Agil-Escrita-de-historia-de-usuario]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Criterios-de-aceite.md -->

# Critérios de aceite

Definem, de forma objetiva, quando uma história está funcionalmente pronta. São o contrato entre PO, Dev Team e QA sobre o comportamento esperado.

## Formato

```
Dado [contexto/estado inicial]
Quando [ação realizada]
Então [resultado esperado]
```

Uma história pode (e geralmente deve) ter mais de um critério, cobrindo o caminho principal e os casos de borda relevantes.

## Boas práticas

- Escreva do ponto de vista de comportamento observável, não de implementação interna
- Cada critério deve ser verificável por um teste, manual ou automatizado
- Evite critérios que dependam de interpretação ("deve ser rápido" → prefira "deve responder em até 2s")
- Critérios não substituem regra de negócio geral — veja [[Regras de negócio vs. critério de aceite|Agil-Regras-de-negocio-vs-criterio-de-aceite]]

Critérios de aceite bem escritos são a base para a [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]] e para a [[Definition of Done|Agil-Definition-of-Done]].

---

[[Voltar: Fluxo agil|Agil-Fluxo-agil]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Estimativa-e-pontuacao.md -->

# Estimativa e pontuação

Estimativa não é previsão de prazo — é uma medida relativa de esforço/complexidade/incerteza, usada para planejar capacidade do ciclo.

## Como o time estima

- Usa pontuação relativa (ex.: sequência de Fibonacci: 1, 2, 3, 5, 8, 13) em vez de horas
- Compara a história nova com histórias já entregues, de pontuação conhecida
- Estima em grupo — divergência grande de pontos entre pessoas é sinal de que a história não está clara o suficiente (volta pro [[Refinamento|Agil-Refinamento]])

## O que a pontuação NÃO é

- Não é compromisso de prazo
- Não deve ser usada para avaliar performance individual — isso destrói a honestidade da estimativa
- Não precisa ser precisa; precisa ser consistente o suficiente para o time perceber tendência ao longo do tempo, veja [[Burndown|Agil-Burndown]]

---

[[Voltar: Fluxo agil|Agil-Fluxo-agil]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Priorizacao-do-backlog.md -->

# Priorização do backlog

Responsabilidade final do [[PO|Agil-PO]], mas informada por sinais de várias fontes.

## O que influencia a priorização

- Valor esperado para o usuário/negócio
- Urgência (ex.: bug crítico vs. melhoria incremental)
- Esforço estimado (veja [[Estimativa e pontuação|Agil-Estimativa-e-pontuacao]]) — valor alto com esforço baixo tende a subir na fila
- Dependências técnicas — às vezes uma história de valor baixo precisa vir antes por destravar outras
- Débito técnico acumulado, veja [[Gestão de dívida técnica|Dev-Gestao-de-divida-tecnica]]

## Prática recomendada

Backlog não é uma lista estática — é revisado continuamente, principalmente após cada [[Review / Demo|Agil-Review-Demo]], quando novo feedback muda o que é mais valioso agora. Itens no topo devem estar sempre em condição de entrar no [[Planning|Agil-Planning]], ou seja, atendendo a [[Definition of Ready|Agil-Definition-of-Ready]].

---

[[Voltar: Fluxo agil|Agil-Fluxo-agil]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Definition-of-Ready.md -->

# Definition of Ready

Checklist que uma história precisa cumprir antes de entrar no [[Planning|Agil-Planning]]. Existe para evitar que o time comece a trabalhar em algo mal definido.

## Critérios

- [ ] Segue a [[Estrutura padrão|Agil-Estrutura-padrao]] (Como/Quero/Para)
- [ ] Tem [[Critérios de aceite|Agil-Criterios-de-aceite]] escritos e testáveis
- [ ] Foi estimada pelo time, veja [[Estimativa e pontuação|Agil-Estimativa-e-pontuacao]]
- [ ] Dependências conhecidas estão mapeadas e, idealmente, resolvidas
- [ ] Anexos necessários estão presentes, veja [[Anexos e evidências (mockup, print, link)|Agil-Anexos-e-evidencias-mockup-print-link]]
- [ ] Passou pelo [[Checklist antes de mandar pro refinamento|Agil-Checklist-antes-de-mandar-pro-refinamento]] e pelo [[Refinamento|Agil-Refinamento]]

## Por que isso importa

Uma história que entra no ciclo sem estar "Ready" quase sempre gera retrabalho: o time começa, descobre ambiguidade no meio, para para perguntar, e a estimativa original perde sentido. É mais barato resolver a ambiguidade antes do ciclo começar.

---

[[Voltar: Fluxo agil|Agil-Fluxo-agil]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Definition-of-Done.md -->

# Definition of Done

Checklist que define quando uma história está de fato pronta — não "código escrito", mas entregue com qualidade e visível em produção (ou pronta pra ser).

## Critérios sugeridos

- [ ] Todos os [[Critérios de aceite|Agil-Criterios-de-aceite]] atendidos
- [ ] Código passou por [[Code review|Dev-Code-review]] e foi integrado à trunk
- [ ] Testes automatizados cobrindo o comportamento, conforme [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]]
- [ ] Pipeline de CI passando, veja [[Pipeline CI/CD|Dev-Pipeline-CI-CD]]
- [ ] Sem impacto negativo perceptível em observabilidade/erros após o deploy, veja [[Observabilidade e logs|Dev-Observabilidade-e-logs]]
- [ ] Documentação relevante atualizada (wiki, ADR, changelog)
- [ ] Demonstrável na [[Review / Demo|Agil-Review-Demo]]

## Diferença para Definition of Ready

A [[Definition of Ready|Agil-Definition-of-Ready]] é o portão de **entrada** no ciclo; a Definition of Done é o portão de **saída**. Uma história pode estar "Ready" e, ainda assim, não passar no "Done" se algo foi descoberto durante a implementação — nesse caso, ela volta para refinamento antes de ser considerada concluída.

---

[[Voltar: Fluxo agil|Agil-Fluxo-agil]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Metricas-e-indicadores.md -->

# Métricas e indicadores

Métricas de processo existem para o time enxergar o próprio funcionamento, não para virar meta de performance individual. Usadas fora desse espírito, elas incentivam gaming em vez de melhoria real.

## Indicadores comuns

- [[Burndown|Agil-Burndown]] — progresso do ciclo atual
- Lead time — tempo entre a história virar "Ready" e ser entregue
- Throughput — quantas histórias o time entrega por ciclo, ao longo do tempo
- Taxa de retrabalho — histórias reabertas após terem sido dadas como "Done"

## Como usar

Métricas servem principalmente para a [[Retrospectiva|Agil-Retrospectiva]]: "nosso lead time subiu, por quê?" é uma pergunta útil; "fulano entregou menos pontos esse mês" não é. Prefira olhar tendência ao longo de vários ciclos a reagir a um único ciclo fora da curva.

---

[[Voltar: Metodologia ágil|Metodologia-agil]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Agil-Burndown.md -->

# Burndown

Gráfico que mostra o trabalho restante (em pontos ou itens) ao longo dos dias do ciclo atual, comparado com a linha ideal de progresso.

## Como ler

- **Linha real acima da ideal** — time está atrasado em relação ao planejado; vale investigar impedimentos na próxima [[Daily|Agil-Daily]]
- **Linha real abaixo da ideal** — time está adiantado, ou o ciclo foi subestimado
- **Linha reta no início e queda no final** — sinal de que histórias grandes só "fecham" perto do fim do ciclo, geralmente indício de histórias mal fatiadas (veja [[Como fatiar uma história grande|Agil-Como-fatiar-uma-historia-grande]])

## Cuidado

Burndown mostra volume de trabalho restante, não qualidade do que já foi feito. Uma linha "perfeita" não significa que não houve retrabalho depois — combine com a taxa de retrabalho e discuta anomalias na [[Retrospectiva|Agil-Retrospectiva]], não durante o ciclo.

---

[[Voltar: Métricas e indicadores|Agil-Metricas-e-indicadores]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Processos-de-desenvolvimento.md -->

# Processos de desenvolvimento

Como o código sai da cabeça de alguém e chega, com segurança, em produção. Esta seção é o núcleo técnico da wiki: convenções de trunk-based development, CI/CD, revisão de código e arquitetura.

Se a [[Metodologia ágil|Metodologia-agil]] define **o quê** e **em que ordem**, esta seção define **como**.

## Nesta seção

- [[Etapas|Dev-Etapas]] — o caminho de uma história desde o design técnico até produção
- [[Processos|Dev-Processos]] — trunk-based, CI, code review, pipeline, gestão de bugs e dívida técnica
- [[arquitetura|Dev-arquitetura]] — visão do sistema, decisões e convenções

---

[[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Etapas.md -->

# Etapas

O caminho técnico que uma história percorre depois de sair do [[Fluxo agil|Agil-Fluxo-agil]] e entrar em desenvolvimento.

```
Ciclo Agil (planejamento do dia a dia técnico)
  → Análise e design técnico
  → Implementação
  → Code review
  → Testes
  → Homologação
  → Deploy
```

Em um modelo [[Trunk-based|Dev-Trunk-based]], essas etapas acontecem em ciclos curtos e frequentes por história — não em uma grande esteira sequencial para várias histórias de uma vez.

## Nesta seção

- [[Ciclo Agil|Dev-Ciclo-Agil]]
- [[Análise e design técnico|Dev-Analise-e-design-tecnico]]
- [[Implementação|Dev-Implementacao]]
- [[Code review|Dev-Code-review]]
- [[Testes|Dev-Testes]]
- [[Homologação|Dev-Homologacao]]
- [[Deploy|Dev-Deploy]]

---

[[Voltar: Processos de desenvolvimento|Processos-de-desenvolvimento]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Ciclo-Agil.md -->

# Ciclo Agil

Como o trabalho técnico se encaixa dentro do ciclo definido pela [[Metodologia ágil|Metodologia-agil]]: a história já chegou "Ready" ([[Definition of Ready|Agil-Definition-of-Ready]]), o time já se comprometeu com ela no [[Planning|Agil-Planning]] — aqui começa o trabalho técnico propriamente dito.

## O que muda em relação ao fluxo ágil "puro"

Em times trunk-based, o ciclo técnico dentro de uma história costuma ser curto (horas, não dias): análise rápida, implementação em commits pequenos, integração contínua na trunk. O ciclo ágil (sprint) dá o ritmo de planejamento; o fluxo técnico dentro dele é praticamente contínuo — veja [[Trunk-based|Dev-Trunk-based]] e [[Migração: de feature branch para trunk|Dev-Migracao-de-feature-branch-para-trunk]] se o time ainda estiver migrando desse modelo.

---

[[Voltar: Etapas|Dev-Etapas]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Analise-e-design-tecnico.md -->

# Análise e design técnico

Antes de escrever código, vale alguns minutos entendendo o impacto da mudança no sistema existente. Para histórias pequenas isso pode ser mental; para histórias com impacto maior, vale registrar.

## Perguntas úteis antes de implementar

- Essa mudança toca algum ponto já mapeado em [[Decisões de arquitetura (ADRs)|Dev-Decisoes-de-arquitetura-ADRs]]?
- Existe [[Modelo de dados|Dev-Modelo-de-dados]] ou [[Integrações externas|Dev-Integracoes-externas]] envolvidos que exigem cuidado extra?
- A mudança pode ser feita em commits pequenos e seguros na trunk, ou precisa de uma [[Feature toggle|Dev-Feature-toggles]] para não quebrar produção no meio do caminho?
- Existe algo semelhante já implementado no sistema que deveria ser seguido como padrão?

## Quando registrar formalmente

Decisões técnicas com impacto amplo (nova dependência, mudança de padrão, escolha entre abordagens concorrentes) merecem um ADR — veja [[Decisões de arquitetura (ADRs)|Dev-Decisoes-de-arquitetura-ADRs]]. Decisões locais, contidas em uma função ou módulo, não precisam desse formalismo.

---

[[Voltar: Etapas|Dev-Etapas]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Implementacao.md -->

# Implementação

Trabalhamos em [[Trunk-based|Dev-Trunk-based]]: código é integrado à branch principal em commits pequenos e frequentes, não acumulado em uma branch longa até "terminar a feature".

## Práticas esperadas

- [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]], cada um seguindo o [[Padrão de commit|Dev-Padrao-de-commit]]
- [[Integrar na main todo dia|Dev-Integrar-na-main-todo-dia]] — não guardar trabalho isolado por mais de um dia
- Funcionalidade incompleta fica protegida por [[Feature toggles|Dev-Feature-toggles]], não por branch separada
- Mudanças que afetam contrato de dados usam [[Parallel change (expand / contract)|Dev-Parallel-change-expand-contract]] para não quebrar nada no meio do caminho
- Todo commit precisa manter o [[Build auto-testável|Dev-Build-auto-testavel]] passando

## Por que isso importa

Commits pequenos e integração frequente reduzem o custo de um merge dar errado e tornam o [[Code review|Dev-Code-review]] mais rápido e mais preciso — é muito mais fácil revisar 50 linhas com contexto claro do que 2000 linhas de uma vez.

---

[[Voltar: Etapas|Dev-Etapas]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Code-review.md -->

# Code review

Toda mudança passa por revisão de outra pessoa antes de ser considerada pronta — mesmo em fluxo trunk-based. O que muda é a forma: veja [[Code review sem PR longo|Dev-Code-review-sem-PR-longo]] para as técnicas que mantêm isso rápido.

## O que o revisor observa

- O código faz o que a história pede, nem mais nem menos
- Legibilidade e nomes claros — o revisor deveria entender sem precisar perguntar o óbvio
- Cobertura de teste condizente com o risco da mudança
- Nada que viole convenções registradas em [[Padrões de código e convenções|Dev-Padroes-de-codigo-e-convencoes]]
- Segurança básica: segredos não commitados, entradas não confiáveis validadas (veja [[Segurança e gestão de segredos|Dev-Seguranca-e-gestao-de-segredos]])

## Como revisar bem

Priorize comentários que bloqueiam (correção, segurança, quebra de contrato) separados de sugestões de estilo. Aprovar com ressalvas menores é melhor do que travar um PR pequeno por preferência pessoal — isso é o que permite manter [[PR de vida curta (horas, não dias)|Dev-PR-de-vida-curta-horas-nao-dias]].

---

[[Voltar: Etapas|Dev-Etapas]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Testes.md -->

# Testes

Testar não é uma etapa separada no fim — é parte de como o código é escrito, para viabilizar [[Build auto-testável|Dev-Build-auto-testavel]] e [[Build de dez minutos|Dev-Build-de-dez-minutos]].

## Camadas

Veja a definição completa em [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]] e a [[Pirâmide de testes|Dev-Piramide-de-testes]] para a proporção esperada entre unitários, integração e ponta a ponta.

## Regra prática

Nenhum critério de aceite deveria ficar sem teste correspondente — veja [[Critérios de aceite|Agil-Criterios-de-aceite]]. Se um bug chega em produção, o primeiro passo depois da correção é perguntar por que o teste não pegou, e adicionar o teste que faltava (veja [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]]).

---

[[Voltar: Etapas|Dev-Etapas]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Homologacao.md -->

# Homologação

Validação em ambiente próximo de produção, antes do deploy final — ver [[Ambientes (dev / staging / prod)|Dev-Ambientes-dev-staging-prod]] para a definição de cada ambiente.

## Quando é necessária

Em fluxo trunk-based com feature toggles, boa parte das mudanças já pode ser validada diretamente em produção, atrás de toggle desligada para o público geral. Homologação manual dedicada fica reservada para mudanças de maior risco: alterações de fluxo de pagamento, migração de dado sensível, integrações externas novas.

## O que validar

- Comportamento fim a fim, com dados o mais realistas possível
- Que a [[Feature toggle|Dev-Feature-toggles]] correspondente liga e desliga sem efeito colateral
- Que a mudança não quebrou nada fora do escopo da história (regressão)

Homologação não substitui teste automatizado — ela cobre o que é caro ou arriscado demais para testar só em produção, não o que já deveria estar coberto por [[Testes|Dev-Testes]].

---

[[Voltar: Etapas|Dev-Etapas]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Deploy.md -->

# Deploy

Em um modelo trunk-based, deploy e release são coisas diferentes: **deploy** é colocar o código em produção; **release** é o momento em que o comportamento novo fica visível para o usuário (geralmente controlado por [[Feature toggles|Dev-Feature-toggles]]).

## Como funciona aqui

- Todo commit que passa no [[Pipeline CI/CD|Dev-Pipeline-CI-CD]] é candidato a deploy — não existe uma janela especial de "dia de deploy"
- Deploy frequente e pequeno reduz o risco de cada mudança individual
- Se algo específico ainda depende de janela ou aprovação manual, isso deveria ser exceção documentada, não regra

## Se algo dá errado

O primeiro recurso é desligar a [[Feature toggle|Dev-Feature-toggles]] relacionada, não reverter o deploy inteiro. Reversão de código só é necessária quando o problema não está isolado atrás de uma toggle — veja [[Build quebrado é prioridade zero|Dev-Build-quebrado-e-prioridade-zero]] e [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]].

---

[[Voltar: Etapas|Dev-Etapas]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Processos.md -->

# Processos

O conjunto de práticas técnicas que sustentam o dia a dia de desenvolvimento: como integramos código, como revisamos, como testamos e como lidamos com bug e dívida técnica.

## Nesta seção

- [[Integração contínua|Dev-Integracao-continua]]
- [[Trunk-based|Dev-Trunk-based]]
- [[Padrão de commit|Dev-Padrao-de-commit]]
- [[Code review sem PR longo|Dev-Code-review-sem-PR-longo]]
- [[Pull request: abertura e aprovação|Dev-Pull-request-abertura-e-aprovacao]]
- [[Ambientes (dev / staging / prod)|Dev-Ambientes-dev-staging-prod]]
- [[Pipeline CI/CD|Dev-Pipeline-CI-CD]]
- [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]]
- [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]]
- [[Gestão de dívida técnica|Dev-Gestao-de-divida-tecnica]]
- [[Segurança e gestão de segredos|Dev-Seguranca-e-gestao-de-segredos]]
- [[Migração: de feature branch para trunk|Dev-Migracao-de-feature-branch-para-trunk]]

---

[[Voltar: Processos de desenvolvimento|Processos-de-desenvolvimento]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Integracao-continua.md -->

# Integração contínua

CI é a prática de integrar o código de todo mundo na trunk com frequência (idealmente, várias vezes por dia), validado automaticamente a cada integração. Não é o nome da ferramenta de pipeline — é a prática.

## Nesta seção

- [[O que é CI de verdade (e o que não é)|Dev-O-que-e-CI-de-verdade-e-o-que-nao-e]]
- [[Por que saímos de feature branch|Dev-Por-que-saimos-de-feature-branch]]
- [[Integrar na main todo dia|Dev-Integrar-na-main-todo-dia]]
- [[Build auto-testável|Dev-Build-auto-testavel]]
- [[Build de dez minutos|Dev-Build-de-dez-minutos]]
- [[Build quebrado é prioridade zero|Dev-Build-quebrado-e-prioridade-zero]]
- [[Conflitos semânticos: o que o merge não pega|Dev-Conflitos-semanticos-o-que-o-merge-nao-pega]]

Veja também [[Trunk-based|Dev-Trunk-based]] — CI de verdade praticamente exige trunk-based, e vice-versa.

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-O-que-e-CI-de-verdade-e-o-que-nao-e.md -->

# O que é CI de verdade (e o que não é)

## CI de verdade é

- Todo mundo integrando na mesma branch principal, pelo menos uma vez por dia (veja [[Integrar na main todo dia|Dev-Integrar-na-main-todo-dia]])
- Cada integração disparando um [[Build auto-testável|Dev-Build-auto-testavel]] automaticamente
- Build ficando verde a maior parte do tempo, e sendo tratado como [[Build quebrado é prioridade zero|Dev-Build-quebrado-e-prioridade-zero]] quando quebra
- Feedback rápido — veja [[Build de dez minutos|Dev-Build-de-dez-minutos]]

## O que não é CI, mesmo que use uma ferramenta de CI

- **Ter um pipeline configurado** não é CI se as branches ficam dias sem integrar na main — é só automação de build isolado
- **Rodar testes só no PR** não é suficiente se o PR fica aberto por dias antes de mergear — o problema não é a ferramenta, é o atraso na integração
- **Branch por feature com merge no final** é o oposto do princípio de CI, mesmo com pipeline verde o tempo todo, porque adia justamente o momento em que os conflitos (inclusive os semânticos) aparecem

## Por que a distinção importa

O valor de CI vem de detectar problemas de integração cedo, quando são baratos de corrigir. Pipeline bonito sem integração frequente só empurra esse custo para mais tarde, quando fica mais caro.

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Por-que-saimos-de-feature-branch.md -->

# Por que saímos de feature branch

## Os problemas que o modelo de feature branch trazia

- **Merge tardio e doloroso** — quanto mais tempo uma branch vive isolada, mais ela diverge da main, e maior o conflito quando finalmente é integrada
- **Conflitos semânticos escondidos** — o Git resolve conflito de texto, mas duas branches podem mudar comportamentos que colidem sem gerar conflito de merge algum, veja [[Conflitos semânticos: o que o merge não pega|Dev-Conflitos-semanticos-o-que-o-merge-nao-pega]]
- **Feedback tardio** — problemas de integração só apareciam no fim da feature, quando já era caro corrigir
- **PRs gigantes** — branch longa gera PR grande, difícil de revisar de verdade (veja [[PR de vida curta (horas, não dias)|Dev-PR-de-vida-curta-horas-nao-dias]])
- **Falsa sensação de isolamento** — trabalhar isolado numa branch não protege ninguém; só adia o encontro com a realidade do resto do código

## O que fizemos no lugar

Adotamos [[Trunk-based|Dev-Trunk-based]]: commits pequenos, integrados direto na trunk, com [[Feature toggles|Dev-Feature-toggles]] para esconder trabalho incompleto. Quem estiver migrando um fluxo antigo, veja [[Migração: de feature branch para trunk|Dev-Migracao-de-feature-branch-para-trunk]].

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Integrar-na-main-todo-dia.md -->

# Integrar na main todo dia

Regra prática: nenhum trabalho fica isolado do resto do código por mais de um dia. Isso é o que efetivamente diferencia CI de "ter uma ferramenta de CI" — veja [[O que é CI de verdade (e o que não é)|Dev-O-que-e-CI-de-verdade-e-o-que-nao-e]].

## Como viabilizar isso na prática

- Fatiar o trabalho em [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]] que fazem sentido sozinhos
- Trabalho incompleto vai para a trunk atrás de [[Feature toggles|Dev-Feature-toggles]], nunca fica represado numa branch
- Mudança de contrato de dado usa [[Parallel change (expand / contract)|Dev-Parallel-change-expand-contract]] para permitir integração incremental
- Se uma tarefa não cabe em commits que integrem todo dia, ela provavelmente está grande demais — reveja o fatiamento, veja [[Como fatiar uma história grande|Agil-Como-fatiar-uma-historia-grande]]

## O que isso evita

Divergência acumulada. Cada dia sem integrar é um dia a mais de distância entre o seu código e o código de todo mundo — e essa distância cresce mais rápido do que parece.

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Build-auto-testavel.md -->

# Build auto-testável

Um build auto-testável roda sozinho, sem intervenção manual, e retorna um veredito claro: passou ou falhou. Se validar exige alguém clicando em telas manualmente, não é auto-testável — e não escala.

## Requisitos

- Todo commit dispara o build automaticamente no [[Pipeline CI/CD|Dev-Pipeline-CI-CD]]
- O build inclui os testes definidos na [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]]
- O resultado é binário e visível para o time inteiro — sem "passou mas com umas falhas que a gente ignora"
- Testes flaky (que falham aleatoriamente sem mudança real) são tratados como bug de prioridade alta, não silenciados

## Por que isso é a base de tudo

Sem build auto-testável, não existe [[Integração contínua|Dev-Integracao-continua]] de verdade — é impossível saber se um commit quebrou algo sem alguém validar manualmente, o que mata a velocidade de integrar todo dia.

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Build-de-dez-minutos.md -->

# Build de dez minutos

Dez minutos é uma meta prática, não um número mágico: é aproximadamente o tempo que uma pessoa consegue esperar sem perder o contexto do que estava fazendo. Se o build demora mais que isso, as pessoas começam a integrar com menos frequência para evitar a espera — o que corrói a [[Integração contínua|Dev-Integracao-continua]] na raiz.

## Como manter o build rápido

- Testes unitários (a maioria, veja [[Pirâmide de testes|Dev-Piramide-de-testes]]) rodam em paralelo e não dependem de rede ou banco real
- Suítes mais lentas (integração ampla, ponta a ponta) rodam separadas, veja [[Suíte de commit vs. suíte noturna|Dev-Suite-de-commit-vs-suite-noturna]]
- Builds rodam em paralelo entre si quando possível, não em série
- Dependências de build são cacheadas entre execuções

## Se o build já passou de dez minutos

Trate como um problema real do time, não como estado normal. Identifique o gargalo (geralmente é um conjunto pequeno de testes lentos) e mova o que puder para a suíte noturna, sem perder cobertura do que precisa de feedback imediato.

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Build-quebrado-e-prioridade-zero.md -->

# Build quebrado é prioridade zero

Enquanto a trunk está com o build quebrado, ninguém mais consegue integrar com confiança — o problema de uma pessoa vira o problema do time inteiro.

## Regra prática

- Build quebrado na trunk interrompe qualquer outro trabalho até ser corrigido ou revertido
- Quem quebrou tem responsabilidade primária de corrigir, mas qualquer pessoa do time pode e deve ajudar
- Se a correção não é óbvia em poucos minutos, reverta o commit e investigue com calma depois — trunk vermelha por muito tempo é pior do que um revert
- Não se some novos commits em cima de uma trunk quebrada, mesmo que "não relacionados" — isso mistura causas e atrasa o diagnóstico

## Por que isso não é exagero

Trunk quebrada bloqueia deploys (veja [[Deploy|Dev-Deploy]]) e destrói a confiança do time no próprio pipeline. Se build quebrado vira algo "normal" e demorado de corrigir, o time para de confiar no sinal verde/vermelho — e aí o [[Build auto-testável|Dev-Build-auto-testavel]] perde o sentido.

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Conflitos-semanticos-o-que-o-merge-nao-pega.md -->

# Conflitos semânticos: o que o merge não pega

Um merge sem conflito de texto não significa que o código continua correto. Duas mudanças podem alterar arquivos diferentes, sem nenhum conflito textual, e ainda assim quebrar o comportamento do sistema quando combinadas.

## Exemplos comuns

- Uma pessoa renomeia um campo em um lugar; outra adiciona código novo usando o nome antigo, em arquivo diferente
- Uma pessoa muda o comportamento de uma função; outra escreve um teste ou uma chamada que dependia do comportamento antigo
- Duas mudanças, cada uma correta isoladamente, juntas violam uma regra de negócio (ex.: duas validações que deveriam ser mutuamente exclusivas)

## Por que isso reforça a necessidade de integração frequente

Quanto mais tempo passa entre integrações, mais mudanças se acumulam sem serem testadas juntas — e conflito semântico só aparece quando o código roda de verdade, não no diff. Isso é outro motivo forte para [[Integrar na main todo dia|Dev-Integrar-na-main-todo-dia]] e manter [[Build auto-testável|Dev-Build-auto-testavel]] com cobertura real, não só compilação.

---

[[Voltar: Integração contínua|Dev-Integracao-continua]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Trunk-based.md -->

# Trunk-based

Todo mundo desenvolve direto contra uma única branch principal (a trunk/main), em commits pequenos e frequentes, sem branches de feature de vida longa. É o modelo que viabiliza [[Integração contínua|Dev-Integracao-continua]] de verdade — veja [[Por que saímos de feature branch|Dev-Por-que-saimos-de-feature-branch]] para o motivo da mudança.

## Nesta seção

- [[Regras da main|Dev-Regras-da-main]]
- [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]]
- [[Feature toggles|Dev-Feature-toggles]]
- [[Branch by abstraction|Dev-Branch-by-abstraction]]
- [[Parallel change (expand / contract)|Dev-Parallel-change-expand-contract]]
- [[Keystone interface|Dev-Keystone-interface]]
- [[Quando ainda cabe uma branch curta|Dev-Quando-ainda-cabe-uma-branch-curta]]
- [[Release branch: se e quando usar|Dev-Release-branch-se-e-quando-usar]]

Se o time ainda está saindo de um modelo de feature branch, veja [[Migração: de feature branch para trunk|Dev-Migracao-de-feature-branch-para-trunk]].

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Regras-da-main.md -->

# Regras da main

A trunk é compartilhada por todo mundo — as regras existem para que ela fique sempre em estado confiável.

## Regras

1. A main nunca fica com o [[Build auto-testável|Dev-Build-auto-testavel]] quebrado — se quebrar, vira [[Build quebrado é prioridade zero|Dev-Build-quebrado-e-prioridade-zero]]
2. Todo commit chega via [[Pull request: abertura e aprovação|Dev-Pull-request-abertura-e-aprovacao]], mesmo sendo pequeno — revisão não é opcional
3. Nenhuma funcionalidade incompleta fica visível para o usuário final — use [[Feature toggles|Dev-Feature-toggles]]
4. Ninguém força push (`push --force`) na main
5. Reverter um commit problemático é sempre uma opção válida e rápida — melhor que deixar a main instável tentando corrigir ao vivo

## Consequência prática

Essas regras só funcionam se o time confiar nelas de fato. Se alguém contorna a regra "porque essa mudança é pequena, não precisa de review", a trunk deixa de ser confiável para todo mundo, não só para quem pulou a etapa.

---

[[Voltar: Trunk-based|Dev-Trunk-based]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Commits-pequenos-e-frequentes.md -->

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

<!-- END FILE -->

<!-- FILE: Dev-Feature-toggles.md -->

# Feature toggles

Uma chave que liga/desliga um comportamento em runtime, sem precisar de novo deploy. É a principal ferramenta que permite integrar código incompleto na trunk sem expor nada quebrado ao usuário — veja [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]].

## Tipos comuns

- **Release toggle** — esconde uma funcionalidade em desenvolvimento até estar pronta; de vida curta
- **Ops toggle** — liga/desliga algo por segurança operacional (ex.: desligar uma integração instável); pode viver mais tempo
- **Experiment toggle** — controla exposição parcial para teste A/B
- **Permission toggle** — controla acesso por tipo de usuário/plano

## Regra prática

Toggle é dívida técnica por definição — ela existe temporariamente. Toda release toggle deveria ter um plano claro de remoção assim que a funcionalidade estiver estável e 100% liberada; toggles esquecidas acumulam e tornam o código difícil de raciocinar. Trate a limpeza como parte de [[Gestão de dívida técnica|Dev-Gestao-de-divida-tecnica]].

---

[[Voltar: Trunk-based|Dev-Trunk-based]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Branch-by-abstraction.md -->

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

<!-- END FILE -->

<!-- FILE: Dev-Parallel-change-expand-contract.md -->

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

<!-- END FILE -->

<!-- FILE: Dev-Keystone-interface.md -->

# Keystone interface

Numa mudança grande, dividida em vários commits pequenos, o "keystone" é a última peça que efetivamente ativa o novo comportamento — como a pedra-chave de um arco, que só torna a estrutura funcional quando é colocada.

## Como usar

Ao dividir uma mudança grande (ex.: uma nova integração externa) em vários commits pequenos integrados à trunk, a maior parte do trabalho pode entrar "inerte" — código novo que existe mas ainda não é chamado por ninguém, ou está atrás de uma [[Feature toggle|Dev-Feature-toggles]] desligada. O commit "keystone" é o que liga esse trabalho ao restante do sistema — geralmente o que ativa a toggle, ou o que troca a chamada antiga pela nova.

## Por que isso ajuda

Permite revisar e integrar a maior parte do trabalho aos poucos, com risco baixo (código inerte não afeta ninguém), e concentrar a atenção extra de revisão só no commit final que efetivamente muda o comportamento em produção.

---

[[Voltar: Trunk-based|Dev-Trunk-based]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Quando-ainda-cabe-uma-branch-curta.md -->

# Quando ainda cabe uma branch curta

Trunk-based não significa "proibido usar branch" — significa que branch de feature de vida longa não é o padrão. Uma branch de vida curtíssima (horas, quase nunca mais que um dia) ainda tem uso legítimo.

## Casos aceitáveis

- Um commit único que ainda está sendo ajustado antes de abrir o PR
- Experimentação rápida que talvez nem vire commit
- Um hotfix que precisa de isolamento momentâneo antes de ser revisado com urgência (veja [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]])

## O que caracteriza uso incorreto

Se a branch:
- Vive mais de um dia
- Acumula mais de um commit logicamente distinto
- Está esperando outra coisa terminar antes de poder integrar

...ela deixou de ser uma branch curta e virou uma feature branch disfarçada, com os mesmos problemas descritos em [[Por que saímos de feature branch|Dev-Por-que-saimos-de-feature-branch]].

---

[[Voltar: Trunk-based|Dev-Trunk-based]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Release-branch-se-e-quando-usar.md -->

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

<!-- END FILE -->

<!-- FILE: Dev-Padrao-de-commit.md -->

# Padrão de commit

Mensagem de commit é documentação — explica o "porquê" para quem for ler o histórico depois, inclusive você mesmo daqui a seis meses.

## Formato sugerido

```
tipo: resumo curto no imperativo (até ~72 caracteres)

Corpo opcional explicando o porquê da mudança, não o que
o diff já mostra. Quebre linhas em ~72 caracteres.

Referência: ID-DO-REQUISITO / ID-DA-HISTORIA
```

## Tipos comuns

`feat` (funcionalidade nova), `fix` (correção de bug), `refactor` (mudança sem alterar comportamento), `test` (só testes), `docs` (documentação), `chore` (manutenção, dependências).

## Por que a referência ao requisito/história importa

É o elo mais básico da [[Rastreabilidade de requisitos|Rastreabilidade-de-requisitos]] — sem ele, é difícil reconstruir depois por que um commit específico existe. Veja [[Da história ao commit|Rastreabilidade-Da-historia-ao-commit]].

## Regra prática

Um commit deve poder ser resumido em uma frase porque faz uma coisa só — se a mensagem precisa de "e também", o commit provavelmente deveria ser dois (veja [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]]).

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Code-review-sem-PR-longo.md -->

# Code review sem PR longo

Revisão de código continua obrigatória em trunk-based — o que muda é que ela precisa acontecer rápido, para não virar gargalo que empurra o time de volta para branches longas.

## Nesta seção

- [[Pair / mob programming|Dev-Pair-mob-programming]]
- [[PR de vida curta (horas, não dias)|Dev-PR-de-vida-curta-horas-nao-dias]]
- [[Review pós-merge|Dev-Review-pos-merge]]

## Princípio geral

Escolha a técnica pelo risco da mudança: pair/mob programming para trabalho com alta incerteza técnica, PR curto para o caso comum, review pós-merge só para mudanças de baixíssimo risco onde esperar aprovação prévia custa mais do que vale.

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Pair-mob-programming.md -->

# Pair / mob programming

Duas (pair) ou mais (mob) pessoas escrevendo código juntas, em tempo real. A revisão acontece durante a escrita, não depois — o que permite integrar direto na trunk sem esperar aprovação assíncrona de PR.

## Quando vale a pena

- Problema com alta incerteza técnica, onde discutir junto evita retrabalho
- Onboarding de alguém novo no time ou numa parte desconhecida do código (veja [[Primeira tarefa: passo a passo|Onboarding-Primeira-tarefa-passo-a-passo]])
- Mudança de alto risco, onde o custo de um erro é maior que o custo de duas pessoas no mesmo problema

## Cuidados

Não é o modelo padrão para todo o trabalho — usar pair/mob o tempo todo reduz a capacidade paralela do time. Use de forma direcionada, não como substituto geral do [[Code review|Dev-Code-review]].

---

[[Voltar: Code review sem PR longo|Dev-Code-review-sem-PR-longo]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-PR-de-vida-curta-horas-nao-dias.md -->

# PR de vida curta (horas, não dias)

O modelo padrão de revisão do time: PR pequeno, aberto e fechado no mesmo dia. Isso só é viável porque os commits já são pequenos (veja [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]]).

## Como manter curto

- Um PR corresponde a um commit lógico, não a uma feature inteira
- Avise o time quando abrir um PR — revisão rápida depende de resposta rápida
- Priorize revisar PR de outra pessoa antes de começar algo novo seu
- Se um PR está demorando para ser revisado, é sinal de time sobrecarregado, não de que revisão pode esperar

## O que fazer quando surge um problema maior durante a revisão

Se o revisor identificar um problema que exige discussão longa, não trave o PR nessa discussão — extraia a dúvida para uma conversa separada (ou pair programming) e deixe o PR original seguir, ou feche-o e reabra menor.

---

[[Voltar: Code review sem PR longo|Dev-Code-review-sem-PR-longo]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Review-pos-merge.md -->

# Review pós-merge

Para mudanças de risco muito baixo, o commit é integrado direto na trunk e revisado logo depois, em vez de esperar aprovação antes de integrar. Prioriza velocidade de integração sobre o portão prévio de aprovação.

## Quando é aceitável

- Correção trivial e óbvia (typo, ajuste de log, atualização de dependência menor)
- O autor tem alto contexto e confiança do time naquela área específica do código
- O risco de reverter, se algo estiver errado, é baixo e rápido

## Quando não usar

Mudança que afeta comportamento visível ao usuário, dado sensível, segurança (veja [[Segurança e gestão de segredos|Dev-Seguranca-e-gestao-de-segredos]]) ou contrato entre times — esses casos sempre passam por [[PR de vida curta (horas, não dias)|Dev-PR-de-vida-curta-horas-nao-dias]] antes de integrar.

## Responsabilidade do autor

Quem usa review pós-merge assume a responsabilidade de reverter o próprio commit rapidamente se o revisor apontar problema depois — não é "menos revisão", é revisão reordenada.

---

[[Voltar: Code review sem PR longo|Dev-Code-review-sem-PR-longo]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Pull-request-abertura-e-aprovacao.md -->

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

<!-- END FILE -->

<!-- FILE: Dev-Ambientes-dev-staging-prod.md -->

# Ambientes (dev / staging / prod)

| Ambiente | Propósito | Quem usa |
|---|---|---|
| Dev/local | Desenvolvimento e teste individual, veja [[Setup do ambiente local\|Onboarding-Setup-do-ambiente-local]] | Cada dev na própria máquina |
| Staging/homologação | Validação próxima de produção antes de mudanças de maior risco | Time e QA, veja [[Homologação\|Dev-Homologacao]] |
| Produção | Ambiente real, usado por usuários de verdade | Todo mundo depende dele estar saudável |

## Como um commit chega a cada ambiente

Todo commit que passa no [[Pipeline CI/CD|Dev-Pipeline-CI-CD]] é automaticamente candidato a produção — não existe promoção manual demorada entre ambientes para o fluxo comum. Staging é usado pontualmente, não como etapa obrigatória de todo commit.

## Regra prática

Nenhum ambiente de staging deve divergir tanto de produção a ponto de "passar em staging" não significar nada. Se staging usa dados, configuração ou infraestrutura muito diferentes de produção, ele deixa de ser confiável como sinal.

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Pipeline-CI-CD.md -->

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

<!-- END FILE -->

<!-- FILE: Dev-Estrategia-de-testes-automatizados.md -->

# Estratégia de testes automatizados

Testes automatizados são o que torna possível ter um [[Build auto-testável|Dev-Build-auto-testavel]] e, por consequência, [[Integração contínua|Dev-Integracao-continua]] de verdade.

## Nesta seção

- [[Pirâmide de testes|Dev-Piramide-de-testes]]
- [[Testes que rodam no pre-commit|Dev-Testes-que-rodam-no-pre-commit]]
- [[Suíte de commit vs. suíte noturna|Dev-Suite-de-commit-vs-suite-noturna]]

## Princípio geral

Todo [[Critérios de aceite|Agil-Criterios-de-aceite]] deveria ter um teste correspondente. A cobertura existe para dar confiança de integrar rápido, não para bater uma métrica de porcentagem — 100% de cobertura com testes ruins vale menos que 70% de cobertura com testes que realmente pegam regressão.

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Piramide-de-testes.md -->

# Pirâmide de testes

```
        /\
       /  \      E2E (poucos, lentos, caros)
      /----\
     /      \    Integração (moderados)
    /--------\
   /          \  Unitários (muitos, rápidos, baratos)
  /------------\
```

## Por que essa proporção

Testes unitários são rápidos e baratos de escrever e manter — devem ser a maioria, cobrindo lógica de negócio isolada. Testes de integração validam que as peças conversam entre si (banco, filas, chamadas entre módulos). Testes ponta a ponta (E2E) validam o fluxo completo do ponto de vista do usuário, mas são lentos, caros de manter e mais frágeis — por isso ficam reservados para os fluxos mais críticos.

## Sinal de pirâmide invertida

Se a maior parte da cobertura vem de testes E2E, o [[Build de dez minutos|Dev-Build-de-dez-minutos]] fica inviável e a suíte fica frágil (quebra por motivos não relacionados à mudança). Isso costuma indicar que a lógica de negócio não está isolada o suficiente para ser testada em unitário.

---

[[Voltar: Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Testes-que-rodam-no-pre-commit.md -->

# Testes que rodam no pre-commit

Um subconjunto pequeno e muito rápido de verificações que roda localmente antes do commit ser criado — feedback quase instantâneo, antes mesmo de chegar ao [[Pipeline CI/CD|Dev-Pipeline-CI-CD]].

## O que cabe aqui

- Lint e formatação automática
- Testes unitários mais rápidos e diretamente relacionados ao arquivo alterado
- Checagem de segredo acidentalmente commitado

## O que não cabe aqui

Qualquer coisa que demore mais que alguns segundos. Testes de integração, E2E ou a suíte completa ficam para o pipeline (veja [[Suíte de commit vs. suíte noturna|Dev-Suite-de-commit-vs-suite-noturna]]) — pre-commit lento faz as pessoas pularem o hook com `--no-verify`, o que anula o propósito dele.

---

[[Voltar: Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Suite-de-commit-vs-suite-noturna.md -->

# Suíte de commit vs. suíte noturna

Nem todo teste precisa (ou consegue) rodar dentro do orçamento do [[Build de dez minutos|Dev-Build-de-dez-minutos]]. Separar as suítes por frequência resolve esse conflito sem perder cobertura.

## Suíte de commit

Roda a cada push, faz parte do [[Pipeline CI/CD|Dev-Pipeline-CI-CD]] que bloqueia merge. Cobre a base da [[Pirâmide de testes|Dev-Piramide-de-testes]]: unitários e integração mais rápida. Precisa terminar dentro da meta de dez minutos.

## Suíte noturna

Roda em horário agendado (ou por gatilho manual), sem bloquear ninguém. Cobre testes mais lentos: E2E completo, testes de performance/carga, testes de compatibilidade mais amplos.

## O que fazer quando a suíte noturna quebra

Diferente do build de commit, quebra na suíte noturna não é [[Build quebrado é prioridade zero|Dev-Build-quebrado-e-prioridade-zero]] no sentido de travar todo mundo — mas precisa ser investigada no mesmo dia, antes que se acumule e vire ruído que o time aprende a ignorar.

---

[[Voltar: Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Gestao-de-bugs-e-hotfix.md -->

# Gestão de bugs e hotfix

## Bug comum

Entra no backlog como qualquer outra demanda, passa por [[Grooming de requisitos|Agil-Grooming-de-requisitos]] e [[Priorização do backlog|Agil-Priorizacao-do-backlog]] junto com o PO — a urgência é um fator de prioridade, não um motivo para pular o processo.

## Hotfix (bug crítico em produção)

1. Confirme que é realmente crítico (impacto real em produção, sem alternativa de contorno)
2. Se o comportamento problemático está atrás de uma [[Feature toggle|Dev-Feature-toggles]], desligar a toggle é geralmente mais rápido e seguro que corrigir e reimplantar
3. Se não há toggle, corrija com o menor commit possível, seguindo o [[Padrão de commit|Dev-Padrao-de-commit]], e passe por revisão — mesmo urgente, hotfix sem revisão nenhuma é como o problema piora
4. Depois do fix em produção, escreva o teste que faltava para pegar esse caso (veja [[Testes|Dev-Testes]])

## Depois do incidente

Todo hotfix relevante merece uma investigação de causa raiz, não só o conserto do sintoma — isso alimenta tanto a [[Retrospectiva|Agil-Retrospectiva]] quanto, quando aplicável, a [[Investigação de incidente|Rastreabilidade-Investigacao-de-incidente]].

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Gestao-de-divida-tecnica.md -->

# Gestão de dívida técnica

Dívida técnica é toda decisão que trocou qualidade/robustez por velocidade, de forma consciente ou não, e que vai cobrar juros (mais esforço no futuro) se não for paga.

## Fontes comuns

- [[Feature toggles|Dev-Feature-toggles]] esquecidas depois que a funcionalidade já estabilizou
- Atalho tomado sob pressão de prazo, sem o teste ou refatoração correspondente
- Código antigo que não segue mais os [[Padrões de código e convenções|Dev-Padroes-de-codigo-e-convencoes]] atuais
- Dependência desatualizada ou biblioteca sem manutenção

## Como gerenciar

- Toda dívida relevante entra no backlog como item visível, com contexto de por que existe — dívida invisível nunca é paga
- O PO prioriza junto com o resto do backlog (veja [[Priorização do backlog|Agil-Priorizacao-do-backlog]]) — dívida técnica não é "trabalho paralelo" isolado do fluxo normal
- Refatoração de escopo pequeno acontece continuamente, dentro do próprio trabalho do dia a dia, sem precisar virar item formal

## Regra prática

Dívida técnica não é sempre ruim — às vezes é a decisão certa para entregar valor rápido. O problema é dívida não registrada, que ninguém decidiu pagar porque ninguém sabe que ela existe.

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Seguranca-e-gestao-de-segredos.md -->

# Segurança e gestão de segredos

## Segredos (senhas, chaves de API, tokens)

- Nunca commitados em texto plano no repositório, nem em histórico antigo
- Vivem em um gestor de segredos dedicado (cofre), nunca em `.env` versionado — apenas `.env.example` sem valores reais
- Acesso a segredos de produção é restrito e auditável, não compartilhado por chat
- O [[Pipeline CI/CD|Dev-Pipeline-CI-CD]] inclui checagem automática de segredo vazado em cada commit

## Se um segredo vazar

Revogar/rotacionar o segredo imediatamente é mais importante que remover do histórico do Git — um segredo exposto deve ser considerado comprometido mesmo depois de "apagado", porque cópias podem já ter sido feitas. Trate como incidente, com investigação de causa, semelhante a um [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]] crítico.

## No código

- Toda entrada externa (usuário, API de terceiros) é tratada como não confiável e validada
- Dependências são mantidas atualizadas; vulnerabilidades conhecidas não ficam paradas no backlog como "baixa prioridade" indefinidamente
- Revisão de segurança básica faz parte do [[Code review|Dev-Code-review]] normal, não é uma etapa separada e opcional

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Migracao-de-feature-branch-para-trunk.md -->

# Migração: de feature branch para trunk

Migrar um time inteiro de feature branch para [[Trunk-based|Dev-Trunk-based]] é uma mudança de hábito, não só de configuração de Git — vale planejar em etapas em vez de decretar de um dia para o outro.

## Nesta seção

- [[Diagnóstico do fluxo atual|Dev-Diagnostico-do-fluxo-atual]]
- [[Pré-requisitos técnicos|Dev-Pre-requisitos-tecnicos]]
- [[Plano de transição por etapas|Dev-Plano-de-transicao-por-etapas]]
- [[Métricas de acompanhamento|Dev-Metricas-de-acompanhamento]]

---

[[Voltar: Processos|Dev-Processos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Diagnostico-do-fluxo-atual.md -->

# Diagnóstico do fluxo atual

Antes de mudar qualquer coisa, entenda onde o time está de fato — não onde acha que está.

## Perguntas para mapear o estado atual

- Quanto tempo, em média, uma branch de feature vive antes de ser mergeada?
- Quantos PRs abertos existem simultaneamente, e há quanto tempo cada um está esperando?
- Existe suíte de testes automatizada hoje? Ela roda em quanto tempo?
- Quantas vezes por semana o time enfrenta conflito de merge doloroso?
- O time já usa alguma forma de [[Feature toggles|Dev-Feature-toggles]]?

## Por que isso importa

O plano de migração muda dependendo da resposta. Um time sem nenhum teste automatizado precisa investir em [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]] antes de conseguir confiar em integração direta na trunk — pular essa etapa é a forma mais comum de a migração falhar.

---

[[Voltar: Migração: de feature branch para trunk|Dev-Migracao-de-feature-branch-para-trunk]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Pre-requisitos-tecnicos.md -->

# Pré-requisitos técnicos

Trunk-based sem esses pilares vira instabilidade, não velocidade.

## O que precisa existir antes de migrar

- **[[Build auto-testável|Dev-Build-auto-testavel]]** funcionando de ponta a ponta, com [[Pipeline CI/CD|Dev-Pipeline-CI-CD]] disparando a cada commit
- **Cobertura de teste mínima viável** nas áreas mais críticas do sistema (não precisa ser 100%, mas precisa dar confiança real)
- **Mecanismo de [[Feature toggles|Dev-Feature-toggles]]** disponível — sem ele, é impossível integrar trabalho incompleto com segurança
- **Ambientes definidos** conforme [[Ambientes (dev / staging / prod)|Dev-Ambientes-dev-staging-prod]], para saber onde cada mudança pode ser validada
- **Acordo do time** sobre as [[Regras da main|Dev-Regras-da-main]] — migração técnica sem acordo de time vira caos

## Se algum pré-requisito não existe

Não espere ter tudo perfeito antes de começar — construa o pré-requisito que falta como parte da própria migração, priorizado como qualquer outro trabalho técnico (veja [[Gestão de dívida técnica|Dev-Gestao-de-divida-tecnica]]).

---

[[Voltar: Migração: de feature branch para trunk|Dev-Migracao-de-feature-branch-para-trunk]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Plano-de-transicao-por-etapas.md -->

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

<!-- END FILE -->

<!-- FILE: Dev-Metricas-de-acompanhamento.md -->

# Métricas de acompanhamento

Compare estas métricas contra o [[Diagnóstico do fluxo atual|Dev-Diagnostico-do-fluxo-atual]] feito antes de começar, para saber se a migração está funcionando de verdade.

## O que acompanhar

- Tempo médio de vida de uma branch/PR até o merge
- Frequência de conflito de merge doloroso (deveria cair)
- Tempo do build/pipeline (deveria se manter dentro da meta de [[Build de dez minutos|Dev-Build-de-dez-minutos]])
- Frequência de trunk quebrada, veja [[Build quebrado é prioridade zero|Dev-Build-quebrado-e-prioridade-zero]]
- Quantidade de feature toggles ativas, e há quanto tempo (toggle esquecida é sinal de alerta, veja [[Feature toggles|Dev-Feature-toggles]])

## Como usar

Traga essas métricas para a [[Retrospectiva|Agil-Retrospectiva]] periodicamente durante a migração. Piora temporária em alguma métrica logo no início é esperada — o que importa é a tendência ao longo de várias semanas, não um único ponto fora da curva.

---

[[Voltar: Migração: de feature branch para trunk|Dev-Migracao-de-feature-branch-para-trunk]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-arquitetura.md -->

# arquitetura

Documentação viva do sistema: como ele é estruturado, como os dados fluem, e as decisões que moldaram isso. As páginas desta seção são específicas do produto — servem como esqueleto para o time preencher e manter atualizado.

## Nesta seção

- [[Visão geral do sistema|Dev-Visao-geral-do-sistema]]
- [[Diagrama de componentes|Dev-Diagrama-de-componentes]]
- [[Modelo de dados|Dev-Modelo-de-dados]]
- [[Integrações externas|Dev-Integracoes-externas]]
- [[Decisões de arquitetura (ADRs)|Dev-Decisoes-de-arquitetura-ADRs]]
- [[Padrões de código e convenções|Dev-Padroes-de-codigo-e-convencoes]]
- [[Observabilidade e logs|Dev-Observabilidade-e-logs]]

## Regra prática

Documentação de arquitetura que não é atualizada vira ruído perigoso — pior que não ter documentação, porque engana. Sempre que uma mudança relevante acontece (nova integração, mudança de modelo de dado, nova decisão registrada em ADR), atualize a página correspondente como parte da própria entrega, não depois.

---

[[Voltar: Processos de desenvolvimento|Processos-de-desenvolvimento]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Visao-geral-do-sistema.md -->

# Visão geral do sistema

Ponto de entrada para quem quer entender o sistema em alto nível, antes de mergulhar em componentes específicos. Complementa a [[Boas-vindas e visão do produto|Onboarding-Boas-vindas-e-visao-do-produto]] com uma visão técnica.

## O que deve conter (preencher com o sistema real)

- **Propósito** — o que o sistema faz, em poucas frases
- **Principais componentes** — serviços, módulos ou camadas principais e como se relacionam (detalhado em [[Diagrama de componentes|Dev-Diagrama-de-componentes]])
- **Tecnologias principais** — linguagem, framework, banco de dados, infraestrutura
- **Fronteiras do sistema** — o que é responsabilidade deste sistema e o que é responsabilidade de outro (veja [[Integrações externas|Dev-Integracoes-externas]])
- **Onde encontrar o quê** — mapa rápido de onde ficam as partes mais importantes do código

## Como manter atualizado

Trate mudanças estruturais relevantes (novo componente, mudança de fronteira) como parte da entrega que as causou — inclua a atualização desta página no mesmo PR, não como tarefa separada para "depois".

---

[[Voltar: arquitetura|Dev-arquitetura]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Diagrama-de-componentes.md -->

# Diagrama de componentes

Representação visual de como as partes do sistema se conectam — o complemento visual da [[Visão geral do sistema|Dev-Visao-geral-do-sistema]].

## O que incluir

- Cada componente/serviço principal, como uma caixa
- As conexões entre eles (chamada síncrona, fila assíncrona, evento) com a direção clara
- Fronteiras externas: onde o sistema conversa com [[Integrações externas|Dev-Integracoes-externas]]
- Banco(s) de dados e quem acessa cada um

## Como manter

Prefira uma ferramenta de diagrama versionável como texto (ex.: Mermaid, PlantUML) em vez de imagem estática — assim o diagrama pode ser revisado como código, dentro do próprio [[Code review|Dev-Code-review]], e não fica desatualizado silenciosamente. Se a mudança em código altera a forma como componentes se conectam, atualizar o diagrama faz parte da [[Definition of Done|Agil-Definition-of-Done]] daquela entrega.

---

[[Voltar: arquitetura|Dev-arquitetura]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Modelo-de-dados.md -->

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

<!-- END FILE -->

<!-- FILE: Dev-Integracoes-externas.md -->

# Integrações externas

Todo sistema/serviço de terceiros do qual o produto depende, ou que depende dele.

## Para cada integração, documentar

- Propósito — por que essa integração existe
- Direção — o sistema chama ela, ela chama o sistema, ou os dois
- Contrato — link para a documentação da API/protocolo usado
- O que acontece se ela cair — o sistema degrada graciosamente ou depende dela para funcionar
- Quem é o responsável/contato do lado externo, se aplicável

## Por que documentar isso importa

Integração externa é um dos pontos mais comuns de falha silenciosa e de mudança de contrato inesperada. Ter isso mapeado acelera diagnóstico durante um incidente e é insumo direto para [[Investigação de incidente|Rastreabilidade-Investigacao-de-incidente]]. Mudanças que afetam uma integração existente valem um [[ADR|Dev-Decisoes-de-arquitetura-ADRs]].

---

[[Voltar: arquitetura|Dev-arquitetura]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Decisoes-de-arquitetura-ADRs.md -->

# Decisões de arquitetura (ADRs)

Um ADR (Architecture Decision Record) registra uma decisão técnica importante, o contexto em que foi tomada e as alternativas consideradas — para que, no futuro, ninguém precise adivinhar "por que isso foi feito assim".

## Quando escrever um ADR

- Escolha entre abordagens técnicas concorrentes, com trade-offs reais
- Adoção de uma dependência/biblioteca nova de peso
- Mudança que afeta [[Modelo de dados|Dev-Modelo-de-dados]] ou [[Integrações externas|Dev-Integracoes-externas]] de forma estrutural
- Qualquer decisão que, se questionada daqui a um ano, exigiria mais do que "porque sim" como resposta

Decisões pequenas e locais (dentro de uma função, sem impacto amplo) não precisam desse formalismo — veja [[Análise e design técnico|Dev-Analise-e-design-tecnico]].

## Formato sugerido

```
# ADR NNNN: título curto da decisão

Status: proposto / aceito / substituído por ADR-XXXX
Contexto: qual problema motivou essa decisão
Decisão: o que foi decidido
Alternativas consideradas: o que mais foi avaliado, e por que não foi escolhido
Consequências: o que essa decisão implica, positivo e negativo
```

ADRs não são editados depois de aceitos — se a decisão muda, cria-se um novo ADR que referencia e substitui o anterior, preservando o histórico.

---

[[Voltar: arquitetura|Dev-arquitetura]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Padroes-de-codigo-e-convencoes.md -->

# Padrões de código e convenções

Convenções compartilhadas reduzem a carga cognitiva de ler código de outra pessoa e deixam o [[Code review|Dev-Code-review]] mais rápido, porque libera o revisor para focar em lógica em vez de estilo.

## O que costuma valer a pena padronizar

- Formatação e lint, automatizados (idealmente aplicados no [[Testes que rodam no pre-commit|Dev-Testes-que-rodam-no-pre-commit]], não discutidos manualmente em review)
- Convenção de nomenclatura de arquivos, classes, funções e variáveis
- Estrutura de pastas e onde cada tipo de código deve viver
- Padrão de tratamento de erro e logging (veja [[Observabilidade e logs|Dev-Observabilidade-e-logs]])
- Convenções específicas da stack usada no projeto

## Como manter isso vivo

Preferir automação (lint/formatter configurado) a regra só documentada — regra que só existe em texto é lembrada de forma inconsistente. Quando surge desacordo real sobre um padrão, resolve-se uma vez, documenta-se aqui, e o time segue — reabrir a discussão a cada PR é desperdício.

---

[[Voltar: arquitetura|Dev-arquitetura]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Dev-Observabilidade-e-logs.md -->

# Observabilidade e logs

Capacidade de entender o que o sistema está fazendo em produção sem precisar adivinhar. Fundamental para diagnosticar problemas rápido, principalmente durante um [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]].

## Pilares básicos

- **Logs** — eventos relevantes, estruturados (não texto livre difícil de filtrar), sem dado sensível exposto (veja [[Segurança e gestão de segredos|Dev-Seguranca-e-gestao-de-segredos]])
- **Métricas** — indicadores técnicos (latência, taxa de erro, throughput) monitorados continuamente
- **Alertas** — disparados automaticamente quando uma métrica sai do esperado, direcionados para quem pode agir

## Boas práticas

- Toda [[Feature toggle|Dev-Feature-toggles]] relevante deveria ser observável — saber quem está exposto a qual comportamento
- Erro capturado silenciosamente (sem log, sem métrica) é praticamente um erro que não existe, para efeito de diagnóstico
- Ao investigar um incidente, os logs e métricas do momento são evidência direta — mantenha retenção suficiente para isso, alimentando também a [[Investigação de incidente|Rastreabilidade-Investigacao-de-incidente]]

---

[[Voltar: arquitetura|Dev-arquitetura]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-de-requisitos.md -->

# Rastreabilidade de requisitos

Capacidade de responder, a qualquer momento: por que este código existe, qual requisito o originou, e o caminho completo entre a ideia e o que está rodando em produção. Sem isso, cada investigação vira arqueologia.

## Nesta seção

- [[Por que rastrear|Rastreabilidade-Por-que-rastrear]]
- [[Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]]
- [[Identificadores e nomenclatura|Rastreabilidade-Identificadores-e-nomenclatura]]
- [[Matriz de rastreabilidade|Rastreabilidade-Matriz-de-rastreabilidade]]
- [[Ferramentas e automação|Rastreabilidade-Ferramentas-e-automacao]]
- [[Rastreabilidade sob trunk-based|Rastreabilidade-Rastreabilidade-sob-trunk-based]]
- [[Verificação e auditoria|Rastreabilidade-Verificacao-e-auditoria]]

Rastreabilidade não é burocracia paralela ao trabalho — na prática, ela nasce de hábitos já descritos em [[Processos de desenvolvimento|Processos-de-desenvolvimento]], como o [[Padrão de commit|Dev-Padrao-de-commit]] e a referência ao requisito no [[Pull request: abertura e aprovação|Dev-Pull-request-abertura-e-aprovacao]].

---

[[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Por-que-rastrear.md -->

# Por que rastrear

Rastreabilidade não existe pelo formalismo — ela paga a conta em três situações concretas, recorrentes no dia a dia de qualquer time.

## Nesta seção

- [[Auditoria e conformidade|Rastreabilidade-Auditoria-e-conformidade]]
- [[Análise de impacto de mudança|Rastreabilidade-Analise-de-impacto-de-mudanca]]
- [[Investigação de incidente|Rastreabilidade-Investigacao-de-incidente]]

## O custo de não ter

Sem rastreabilidade, cada uma dessas situações vira trabalho manual de reconstrução: perguntar pessoa por pessoa, vasculhar histórico de conversa, torcer para lembrar por que uma decisão foi tomada há seis meses. O custo é pago de qualquer forma — a única escolha é pagar um pouco a cada commit (mantendo os elos da [[Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]]) ou pagar tudo de uma vez, sob pressão, quando surge a necessidade.

---

[[Voltar: Rastreabilidade de requisitos|Rastreabilidade-de-requisitos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Auditoria-e-conformidade.md -->

# Auditoria e conformidade

Quando um auditor, cliente ou regulador pergunta "quem autorizou essa mudança, e por quê", a resposta precisa ser rastreável — não reconstruída de memória.

## O que a rastreabilidade viabiliza aqui

- Provar que toda mudança em produção tem origem em um requisito aprovado, não em decisão informal não documentada
- Mostrar quem revisou e aprovou cada mudança, via [[Do commit ao PR|Rastreabilidade-Do-commit-ao-PR]]
- Demonstrar que mudanças em dado sensível seguiram o processo de [[Segurança e gestão de segredos|Dev-Seguranca-e-gestao-de-segredos]]
- Gerar evidência histórica sem depender de memória de quem participou

## Prática recomendada

Trate a referência ao requisito/história em cada commit (veja [[Padrão de commit|Dev-Padrao-de-commit]]) como não-negociável nas áreas com exigência de conformidade — é o elo mais barato de manter e o mais caro de reconstruir depois.

---

[[Voltar: Por que rastrear|Rastreabilidade-Por-que-rastrear]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Analise-de-impacto-de-mudanca.md -->

# Análise de impacto de mudança

Antes de mudar um requisito ou uma regra de negócio existente, é preciso saber tudo que depende dela — sem isso, a mudança vira um tiro no escuro.

## O que a rastreabilidade permite responder

- Quais histórias, commits e testes existem por causa deste requisito específico?
- Se eu mudar essa regra, quais partes do sistema (e quais times) são afetados?
- Essa funcionalidade ainda é usada, ou é código órfão que sobrou de um requisito antigo? Veja [[Requisito órfão e código órfão|Rastreabilidade-Requisito-orfao-e-codigo-orfao]]

## Como isso acontece na prática

Depende da cadeia estar íntegra: requisito → história → commit → PR → teste (veja [[Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]]). Com essa cadeia navegável, dá para partir de um requisito e encontrar todo o código relacionado — ou partir de um trecho de código e entender por que ele existe.

---

[[Voltar: Por que rastrear|Rastreabilidade-Por-que-rastrear]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Investigacao-de-incidente.md -->

# Investigação de incidente

Quando algo quebra em produção, a primeira pergunta é "o que mudou recentemente que pode ter causado isso" — rastreabilidade transforma essa pergunta de "vamos perguntar no chat do time" para "vamos consultar o histórico".

## O que ajuda numa investigação

- [[Observabilidade e logs|Dev-Observabilidade-e-logs]] apontando o momento exato do problema
- Histórico de commits/deploys recentes na área afetada, cada um referenciando sua história de origem (veja [[Da história ao commit|Rastreabilidade-Da-historia-ao-commit]])
- Saber qual [[Feature toggle|Dev-Feature-toggles]] foi ligada ou desligada recentemente
- O ADR relacionado, se a área envolvida teve uma decisão de arquitetura registrada (veja [[Decisões de arquitetura (ADRs)|Dev-Decisoes-de-arquitetura-ADRs]])

## Depois do incidente

A investigação alimenta de volta a cadeia: o incidente pode gerar um novo requisito (corrigir a causa raiz), que segue o fluxo normal a partir do [[Grooming de requisitos|Agil-Grooming-de-requisitos]]. Veja também [[Gestão de bugs e hotfix|Dev-Gestao-de-bugs-e-hotfix]] para o processo de correção imediata.

---

[[Voltar: Por que rastrear|Rastreabilidade-Por-que-rastrear]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Cadeia-de-rastreabilidade.md -->

# Cadeia de rastreabilidade

O caminho completo que conecta a intenção original (requisito) ao que está rodando em produção. A cadeia só é útil se todos os elos existirem — um elo quebrado interrompe a navegação em qualquer direção.

```
Requisito → História → Commit → PR → Teste → Release
```

## Nesta seção

- [[Do requisito à história|Rastreabilidade-Do-requisito-a-historia]]
- [[Da história ao commit|Rastreabilidade-Da-historia-ao-commit]]
- [[Do commit ao PR|Rastreabilidade-Do-commit-ao-PR]]
- [[Do PR ao teste|Rastreabilidade-Do-PR-ao-teste]]
- [[Do teste à release|Rastreabilidade-Do-teste-a-release]]

Os [[Identificadores e nomenclatura|Rastreabilidade-Identificadores-e-nomenclatura]] são o que efetivamente amarra os elos entre si.

---

[[Voltar: Rastreabilidade de requisitos|Rastreabilidade-de-requisitos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Do-requisito-a-historia.md -->

# Do requisito à história

O primeiro elo: uma demanda bruta, discutida em [[Grooming de requisitos|Agil-Grooming-de-requisitos]], vira uma ou mais histórias de usuário.

## Como manter o elo

- Toda história referencia o ID do requisito de origem (veja [[Padrão de ID de requisito|Rastreabilidade-Padrao-de-ID-de-requisito]])
- Se um requisito é fatiado em várias histórias (veja [[Como fatiar uma história grande|Agil-Como-fatiar-uma-historia-grande]]), todas mantêm a referência ao requisito original
- Requisitos vindos de fora (chamado de suporte, pedido de stakeholder) mantêm link para a origem, conforme [[Anexos e evidências (mockup, print, link)|Agil-Anexos-e-evidencias-mockup-print-link]]

## Por que esse elo é o mais fácil de perder

É comum a conversa que originou o requisito ficar só no chat ou numa reunião, sem nunca virar texto rastreável. Se o requisito não foi escrito em lugar nenhum antes da história, esse elo já nasce quebrado — vale sempre registrar a origem, mesmo que resumida.

---

[[Voltar: Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Da-historia-ao-commit.md -->

# Da história ao commit

O elo mais mecânico e mais fácil de garantir: todo commit relacionado a uma história inclui o ID dela na mensagem, conforme o [[Padrão de commit|Dev-Padrao-de-commit]].

## Como manter o elo

- ID da história (veja [[Padrão de ID de história|Rastreabilidade-Padrao-de-ID-de-historia]]) presente em cada commit relacionado
- Em trunk-based, uma história vira vários [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]] — todos referenciam a mesma história
- Se um commit não se relaciona a nenhuma história (ex.: ajuste puramente técnico incidental), isso é uma decisão consciente, não um esquecimento

## Automatizando

Esse elo é o mais fácil de automatizar/validar — veja [[Referência ao ticket no commit e no PR|Rastreabilidade-Referencia-ao-ticket-no-commit-e-no-PR]] para como o time faz isso sem depender de disciplina manual.

---

[[Voltar: Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Do-commit-ao-PR.md -->

# Do commit ao PR

O PR agrupa um ou mais commits e registra quem revisou e aprovou a mudança — o elo que conecta código a responsabilidade humana.

## O que garante esse elo

- O PR referencia a mesma história/requisito dos commits que contém, conforme [[Pull request: abertura e aprovação|Dev-Pull-request-abertura-e-aprovacao]]
- A aprovação do [[Code review|Dev-Code-review]] fica registrada — quem revisou, quando, o que foi discutido
- Em [[Review pós-merge|Dev-Review-pos-merge]], o elo continua existindo, só que registrado depois da integração em vez de antes

## Por que importa

Esse elo é o que permite responder "quem revisou essa mudança" numa [[Auditoria e conformidade|Rastreabilidade-Auditoria-e-conformidade]], e "o que mais mudou junto com isso" numa [[Investigação de incidente|Rastreabilidade-Investigacao-de-incidente]].

---

[[Voltar: Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Do-PR-ao-teste.md -->

# Do PR ao teste

O elo que prova que a mudança foi validada, não só revisada visualmente.

## O que garante esse elo

- O [[Pipeline CI/CD|Dev-Pipeline-CI-CD]] roda a [[Estratégia de testes automatizados|Dev-Estrategia-de-testes-automatizados]] em cada PR, e o resultado fica anexado a ele
- Idealmente, o teste novo/alterado no PR mapeia diretamente para um [[Critérios de aceite|Agil-Criterios-de-aceite]] da história de origem
- O histórico de execução do pipeline permanece acessível, não só o resultado do momento

## Por que importa

Sem esse elo, "passou no CI" fica sendo uma afirmação não verificável depois do fato — em uma [[Investigação de incidente|Rastreabilidade-Investigacao-de-incidente]], é importante conseguir confirmar que tipo de teste realmente cobriu (ou não) o comportamento que falhou.

---

[[Voltar: Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Do-teste-a-release.md -->

# Do teste à release

O último elo: saber exatamente quando e como uma mudança testada chegou a ficar visível para o usuário.

## Particularidade em trunk-based

Como [[Deploy|Dev-Deploy]] e release são desacoplados (o código pode estar em produção, atrás de uma [[Feature toggle|Dev-Feature-toggles]] desligada, antes de ser liberado), esse elo precisa registrar duas datas diferentes: quando o código foi implantado e quando a toggle foi ligada para os usuários. Veja [[Feature toggle vinculada ao requisito|Rastreabilidade-Feature-toggle-vinculada-ao-requisito]].

## Por que importa

Sem esse elo, "quando isso foi ao ar" vira uma pergunta surpreendentemente difícil de responder — essencial para [[Changelog e release notes rastreáveis|Rastreabilidade-Changelog-e-release-notes-rastreaveis]] e para reconstruir a linha do tempo numa [[Investigação de incidente|Rastreabilidade-Investigacao-de-incidente]].

---

[[Voltar: Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Identificadores-e-nomenclatura.md -->

# Identificadores e nomenclatura

Os IDs são o que efetivamente amarra os elos da [[Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]] entre si. Sem um padrão consistente, buscar "tudo relacionado a X" vira busca de texto livre, sujeita a erro.

## Nesta seção

- [[Padrão de ID de requisito|Rastreabilidade-Padrao-de-ID-de-requisito]]
- [[Padrão de ID de história|Rastreabilidade-Padrao-de-ID-de-historia]]
- [[Vínculo com o item no board|Rastreabilidade-Vinculo-com-o-item-no-board]]

---

[[Voltar: Rastreabilidade de requisitos|Rastreabilidade-de-requisitos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Padrao-de-ID-de-requisito.md -->

# Padrão de ID de requisito

## Formato sugerido

```
REQ-NNNN
```

Numeração sequencial, sem reaproveitamento — um ID nunca é reutilizado para outro requisito, mesmo que o original tenha sido cancelado. Isso evita ambiguidade ao consultar histórico antigo.

## Onde o ID aparece

- No próprio requisito, criado a partir do [[Grooming de requisitos|Agil-Grooming-de-requisitos]]
- Em toda história derivada dele (veja [[Padrão de ID de história|Rastreabilidade-Padrao-de-ID-de-historia]] e [[Do requisito à história|Rastreabilidade-Do-requisito-a-historia]])
- Na [[Matriz de rastreabilidade|Rastreabilidade-Matriz-de-rastreabilidade]]

## Requisito cancelado ou substituído

Não se apaga o registro — marca-se o status como cancelado/substituído e, se aplicável, referencia-se o novo requisito que o substitui. Isso preserva o histórico para efeito de [[Auditoria e conformidade|Rastreabilidade-Auditoria-e-conformidade]].

---

[[Voltar: Identificadores e nomenclatura|Rastreabilidade-Identificadores-e-nomenclatura]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Padrao-de-ID-de-historia.md -->

# Padrão de ID de história

## Formato sugerido

```
HIST-NNNN (ou o ID nativo gerado pelo board, ex.: PROJ-1234)
```

Se o board de gestão (Jira, Azure Boards etc.) já gera um ID único automaticamente, use esse ID diretamente em vez de criar um sistema paralelo — dois sistemas de numeração para a mesma coisa é fonte garantida de inconsistência.

## Onde o ID aparece

- No commit, seguindo o [[Padrão de commit|Dev-Padrao-de-commit]]
- No PR, conforme [[Pull request: abertura e aprovação|Dev-Pull-request-abertura-e-aprovacao]]
- Linkado ao requisito de origem, veja [[Do requisito à história|Rastreabilidade-Do-requisito-a-historia]]

## Histórias derivadas de uma história maior

Quando uma história é fatiada (veja [[Como fatiar uma história grande|Agil-Como-fatiar-uma-historia-grande]]), cada fatia recebe seu próprio ID, mas todas mantêm referência à história/épico original, preservando o [[Vínculo com o item no board|Rastreabilidade-Vinculo-com-o-item-no-board]].

---

[[Voltar: Identificadores e nomenclatura|Rastreabilidade-Identificadores-e-nomenclatura]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Vinculo-com-o-item-no-board.md -->

# Vínculo com o item no board

O board de gestão (onde a história vive durante o [[Fluxo agil|Agil-Fluxo-agil]]) é a fonte de verdade sobre status e prioridade. O código precisa apontar de volta para lá, não duplicar essa informação.

## Como manter o vínculo

- O ID do item do board aparece no commit e no PR, nunca só no board isoladamente
- O board, por sua vez, referencia o PR/commit relacionado — vínculo em mão dupla
- Quando o board é migrado ou reestruturado, os IDs antigos precisam continuar rastreáveis, mesmo que só como redirecionamento/registro histórico

## Ferramentas

Muitas integrações entre board e repositório fazem esse vínculo automaticamente ao detectar o ID na mensagem de commit ou no PR — veja [[Vínculo automático board ↔ repositório|Rastreabilidade-Vinculo-automatico-board-repositorio]].

---

[[Voltar: Identificadores e nomenclatura|Rastreabilidade-Identificadores-e-nomenclatura]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Matriz-de-rastreabilidade.md -->

# Matriz de rastreabilidade

Uma visão tabular que conecta requisito, história, commit/PR e teste em uma única referência consultável — a materialização prática da [[Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]].

## Nesta seção

- [[Estrutura da matriz|Rastreabilidade-Estrutura-da-matriz]]
- [[Quem mantém e quando atualiza|Rastreabilidade-Quem-mantem-e-quando-atualiza]]
- [[Modelo preenchido (exemplo)|Rastreabilidade-Modelo-preenchido-exemplo]]

## Quando vale montar uma matriz formal

Nem todo time precisa de uma matriz dedicada — se a [[Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]] está bem amarrada por IDs consistentes, ela pode ser consultada sob demanda via [[Ferramentas e automação|Rastreabilidade-Ferramentas-e-automacao]]. Uma matriz explícita vale a pena principalmente sob exigência de auditoria/conformidade formal, ou quando o volume de requisitos torna a consulta manual inviável.

---

[[Voltar: Rastreabilidade de requisitos|Rastreabilidade-de-requisitos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Estrutura-da-matriz.md -->

# Estrutura da matriz

## Colunas sugeridas

| Requisito | História(s) | Commit(s)/PR | Teste(s) | Status | Release |
|---|---|---|---|---|---|
| ID do requisito | ID(s) das histórias derivadas | Referência ao commit/PR | Teste(s) que cobrem o critério de aceite | Aberto / em andamento / concluído | Quando foi liberado ao usuário |

## Princípios

- Uma linha por requisito, não por commit — commits múltiplos de uma mesma história ficam agrupados na mesma célula
- Preencher com referências (IDs, links), não com descrições longas — a matriz aponta para a fonte de verdade, não a substitui
- Se um requisito gerou mudança em produção sem passar por todas as colunas, isso é um sinal de elo quebrado na [[Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]], vale investigar

Veja [[Modelo preenchido (exemplo)|Rastreabilidade-Modelo-preenchido-exemplo]] para um exemplo completo.

---

[[Voltar: Matriz de rastreabilidade|Rastreabilidade-Matriz-de-rastreabilidade]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Quem-mantem-e-quando-atualiza.md -->

# Quem mantém e quando atualiza

Matriz que só é atualizada esporadicamente, "quando alguém lembra", perde valor rapidamente — vira uma foto desatualizada que engana mais do que ajuda.

## Responsabilidade

- Preenchimento da coluna de requisito/história é responsabilidade do [[PO|Agil-PO]], no momento do [[Grooming de requisitos|Agil-Grooming-de-requisitos]]
- Preenchimento de commit/PR/teste é responsabilidade de quem implementa, como parte da própria [[Definition of Done|Agil-Definition-of-Done]] — não uma tarefa administrativa separada
- Preenchimento de release é atualizado no momento do [[Deploy|Dev-Deploy]] ou da ativação da [[Feature toggle|Dev-Feature-toggles]] correspondente

## Quando atualizar

Idealmente, sempre que um elo da [[Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]] é criado — não em lote no fim do ciclo. Se depender de automação (veja [[Ferramentas e automação|Rastreabilidade-Ferramentas-e-automacao]]), boa parte disso pode acontecer sem esforço manual extra.

---

[[Voltar: Matriz de rastreabilidade|Rastreabilidade-Matriz-de-rastreabilidade]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Modelo-preenchido-exemplo.md -->

# Modelo preenchido (exemplo)

Exemplo ilustrativo de uma linha completa da matriz, seguindo a [[Estrutura da matriz|Rastreabilidade-Estrutura-da-matriz]]:

| Requisito | História(s) | Commit(s)/PR | Teste(s) | Status | Release |
|---|---|---|---|---|---|
| REQ-0042 — Permitir exportação de relatório em CSV | HIST-0128 | `feat: exportar relatorio em csv (HIST-0128)` — PR #245 | `test_exporta_relatorio_csv` | Concluído | 2026-03-10, atrás de toggle `export-csv` |

## Como ler

Cada célula é uma referência navegável, não uma descrição solta — a partir de REQ-0042, dá para chegar até o teste que garante que ele continua funcionando, e até a data em que ficou visível para o usuário. É esse encadeamento que sustenta [[Análise de impacto de mudança|Rastreabilidade-Analise-de-impacto-de-mudanca]] e [[Investigação de incidente|Rastreabilidade-Investigacao-de-incidente]].

---

[[Voltar: Matriz de rastreabilidade|Rastreabilidade-Matriz-de-rastreabilidade]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Ferramentas-e-automacao.md -->

# Ferramentas e automação

Rastreabilidade que depende só de disciplina manual degrada com o tempo. Automação transforma a maior parte dela em consequência natural do fluxo de trabalho, não em tarefa extra.

## Nesta seção

- [[Referência ao ticket no commit e no PR|Rastreabilidade-Referencia-ao-ticket-no-commit-e-no-PR]]
- [[Vínculo automático board ↔ repositório|Rastreabilidade-Vinculo-automatico-board-repositorio]]
- [[Geração de relatório de cobertura de requisito|Rastreabilidade-Geracao-de-relatorio-de-cobertura-de-requisito]]
- [[Changelog e release notes rastreáveis|Rastreabilidade-Changelog-e-release-notes-rastreaveis]]

---

[[Voltar: Rastreabilidade de requisitos|Rastreabilidade-de-requisitos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Referencia-ao-ticket-no-commit-e-no-PR.md -->

# Referência ao ticket no commit e no PR

O elo mais barato de automatizar: verificar que todo commit/PR referencia um ID válido, em vez de confiar que cada pessoa vai lembrar de fazer isso manualmente.

## Como automatizar

- Hook de commit (local ou no [[Pipeline CI/CD|Dev-Pipeline-CI-CD]]) que rejeita mensagens sem um ID no formato esperado, veja [[Padrão de commit|Dev-Padrao-de-commit]]
- Template de PR com campo obrigatório para o ID da história
- Validação automática de que o ID referenciado existe de fato no board, não é só um número qualquer digitado

## Por que vale o esforço de configurar isso

Uma vez automatizado, esse elo da [[Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]] deixa de depender de lembrança individual — passa a ser garantido estruturalmente, do mesmo jeito que o [[Build auto-testável|Dev-Build-auto-testavel]] garante qualidade sem depender de alguém lembrar de rodar teste manualmente.

---

[[Voltar: Ferramentas e automação|Rastreabilidade-Ferramentas-e-automacao]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Vinculo-automatico-board-repositorio.md -->

# Vínculo automático board ↔ repositório

A maioria dos boards de gestão (Jira, Azure Boards, GitHub Projects) tem integração nativa com o repositório: ao detectar o ID do item em um commit ou PR, o board exibe automaticamente o link de volta.

## O que configurar

- Integração ativada entre o board e o repositório
- Convenção de ID única e reconhecível pela integração, conforme [[Padrão de ID de história|Rastreabilidade-Padrao-de-ID-de-historia]]
- Transições automáticas de status quando fizer sentido (ex.: PR mergeado move o item para "em homologação")

## Cuidado

Automação de status não substitui julgamento humano — um PR mergeado não significa necessariamente que a história está pronta segundo a [[Definition of Done|Agil-Definition-of-Done]]. Configure a automação para agilizar o vínculo, não para tomar decisões de processo no lugar do time.

---

[[Voltar: Ferramentas e automação|Rastreabilidade-Ferramentas-e-automacao]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Geracao-de-relatorio-de-cobertura-de-requisito.md -->

# Geração de relatório de cobertura de requisito

Relatório que mostra, para cada requisito, se ele tem história, commit, PR e teste associados — essencialmente a [[Matriz de rastreabilidade|Rastreabilidade-Matriz-de-rastreabilidade]] gerada automaticamente em vez de mantida manualmente.

## Como gerar

Se os IDs estão consistentes em todo o fluxo (veja [[Identificadores e nomenclatura|Rastreabilidade-Identificadores-e-nomenclatura]]), um script simples pode cruzar: lista de requisitos do board, commits/PRs que os referenciam, e resultado de teste do [[Pipeline CI/CD|Dev-Pipeline-CI-CD]] associado. O resultado aponta requisitos sem cobertura completa — sem história, sem commit, ou sem teste correspondente.

## Quando rodar

Periodicamente (ex.: antes de cada release) ou sob demanda para auditoria. Não precisa ser tempo real — o valor está em detectar elos quebrados antes que virem problema, não em monitorar continuamente.

---

[[Voltar: Ferramentas e automação|Rastreabilidade-Ferramentas-e-automacao]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Changelog-e-release-notes-rastreaveis.md -->

# Changelog e release notes rastreáveis

Um changelog gerado a partir de commits/PRs com [[Padrão de commit|Dev-Padrao-de-commit]] consistente pode ser (parcialmente) automatizado — cada entrada do changelog aponta de volta para o requisito ou história que a originou.

## Como estruturar

- Cada entrada de release note referencia o ID da história/requisito, não só descreve o que mudou em texto livre
- Gerado automaticamente a partir dos commits/PRs integrados desde a última release, filtrando por tipo (ex.: só `feat` e `fix` aparecem nas notas visíveis ao usuário)
- Mudanças atrás de [[Feature toggle|Dev-Feature-toggles]] ainda desligada não entram nas release notes até serem efetivamente liberadas — veja [[Do teste à release|Rastreabilidade-Do-teste-a-release]]

## Por que importa

Além de comunicar ao usuário o que mudou, um changelog rastreável é a forma mais rápida de reconstruir "o que foi ao ar entre a data X e a data Y" — útil tanto para [[Auditoria e conformidade|Rastreabilidade-Auditoria-e-conformidade]] quanto para uma [[Investigação de incidente|Rastreabilidade-Investigacao-de-incidente]].

---

[[Voltar: Ferramentas e automação|Rastreabilidade-Ferramentas-e-automacao]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Rastreabilidade-sob-trunk-based.md -->

# Rastreabilidade sob trunk-based

[[Trunk-based|Dev-Trunk-based]] muda a forma como rastreabilidade acontece: em vez de "um requisito, uma branch, um merge", temos vários commits pequenos integrados direto na trunk, às vezes atrás de toggle. Isso exige atenção extra para não perder o fio.

## Nesta seção

- [[Commit pequeno com um requisito só|Rastreabilidade-Commit-pequeno-com-um-requisito-so]]
- [[Feature toggle vinculada ao requisito|Rastreabilidade-Feature-toggle-vinculada-ao-requisito]]
- [[Requisito entregue em vários commits|Rastreabilidade-Requisito-entregue-em-varios-commits]]

---

[[Voltar: Rastreabilidade de requisitos|Rastreabilidade-de-requisitos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Commit-pequeno-com-um-requisito-so.md -->

# Commit pequeno com um requisito só

Assim como um commit deve fazer uma coisa só (veja [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]]), ele deveria, na maioria dos casos, se relacionar a um único requisito/história.

## Por que isso ajuda a rastreabilidade

Um commit que mistura duas histórias diferentes quebra a granularidade da [[Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]] — fica impossível saber, só olhando o commit, qual mudança pertence a qual requisito. Isso prejudica diretamente uma [[Análise de impacto de mudança|Rastreabilidade-Analise-de-impacto-de-mudanca]] futura.

## Exceção aceitável

Ajuste puramente incidental descoberto no meio do trabalho (ex.: corrigir um typo em um comentário próximo) pode ir no mesmo commit sem quebrar essa regra — o critério é: a mudança extra é trivial o suficiente para não precisar de rastreabilidade própria.

---

[[Voltar: Rastreabilidade sob trunk-based|Rastreabilidade-Rastreabilidade-sob-trunk-based]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Feature-toggle-vinculada-ao-requisito.md -->

# Feature toggle vinculada ao requisito

Toda [[Feature toggle|Dev-Feature-toggles]] deveria ser rastreável até o requisito que a originou — sem isso, ninguém sabe depois por que ela existe ou se ainda é necessária.

## O que registrar por toggle

- Nome da toggle e o ID do requisito/história que ela esconde
- Data de criação e, se aplicável, data planejada de remoção
- Status atual (desligada, parcialmente ligada, 100% ligada)

## Por que isso evita um problema comum

Sem esse vínculo, toggles esquecidas viram [[Gestão de dívida técnica|Dev-Gestao-de-divida-tecnica]] invisível — ninguém lembra por que existem, e por segurança ninguém remove. Vincular a toggle ao requisito também completa o elo [[Do teste à release|Rastreabilidade-Do-teste-a-release]], permitindo saber exatamente quando o comportamento ficou visível para o usuário.

---

[[Voltar: Rastreabilidade sob trunk-based|Rastreabilidade-Rastreabilidade-sob-trunk-based]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Requisito-entregue-em-varios-commits.md -->

# Requisito entregue em vários commits

Em trunk-based, é normal (e desejável) que uma história grande seja implementada em vários [[Commits pequenos e frequentes|Dev-Commits-pequenos-e-frequentes]] ao longo de dias, em vez de um commit único no fim.

## Como manter a rastreabilidade nesse cenário

- Todos os commits referenciam o mesmo ID de história (veja [[Commit pequeno com um requisito só|Rastreabilidade-Commit-pequeno-com-um-requisito-so]])
- A [[Matriz de rastreabilidade|Rastreabilidade-Matriz-de-rastreabilidade]] agrupa todos eles sob a mesma linha do requisito
- O commit "final" que efetivamente liga tudo — o [[Keystone interface|Dev-Keystone-interface]] — é identificável como tal, para saber quando a história realmente ficou completa

## Diferença para "requisito órfão"

Vários commits para um requisito é normal; commits sem nenhum requisito associado é o problema — veja [[Requisito órfão e código órfão|Rastreabilidade-Requisito-orfao-e-codigo-orfao]].

---

[[Voltar: Rastreabilidade sob trunk-based|Rastreabilidade-Rastreabilidade-sob-trunk-based]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Verificacao-e-auditoria.md -->

# Verificação e auditoria

Rastreabilidade que não é verificada periodicamente tende a degradar sem ninguém perceber — elos quebram silenciosamente até que alguém precise deles numa emergência e descubra que não estão lá.

## Nesta seção

- [[Checklist de rastreabilidade na DoD|Rastreabilidade-Checklist-de-rastreabilidade-na-DoD]]
- [[Requisito órfão e código órfão|Rastreabilidade-Requisito-orfao-e-codigo-orfao]]
- [[Revisão periódica da matriz|Rastreabilidade-Revisao-periodica-da-matriz]]

---

[[Voltar: Rastreabilidade de requisitos|Rastreabilidade-de-requisitos]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Checklist-de-rastreabilidade-na-DoD.md -->

# Checklist de rastreabilidade na DoD

A forma mais eficaz de manter a cadeia íntegra é verificar cada elo no mesmo momento em que a história é dada como pronta — como parte da [[Definition of Done|Agil-Definition-of-Done]], não como auditoria separada depois.

## Itens a adicionar na DoD

- [ ] Todos os commits relacionados referenciam o ID da história, conforme [[Padrão de commit|Dev-Padrao-de-commit]]
- [ ] O PR está linkado à história/requisito de origem
- [ ] Existe teste automatizado cobrindo os [[Critérios de aceite|Agil-Criterios-de-aceite]]
- [ ] Se há [[Feature toggle|Dev-Feature-toggles]] envolvida, ela está vinculada ao requisito (veja [[Feature toggle vinculada ao requisito|Rastreabilidade-Feature-toggle-vinculada-ao-requisito]])
- [ ] Se a mudança gerou ADR, ele está registrado (veja [[Decisões de arquitetura (ADRs)|Dev-Decisoes-de-arquitetura-ADRs]])

## Por que isso é mais barato aqui do que depois

Verificar no momento custa segundos, porque tudo ainda está fresco na memória de quem implementou. Reconstruir depois, numa auditoria ou investigação, custa muito mais.

---

[[Voltar: Verificação e auditoria|Rastreabilidade-Verificacao-e-auditoria]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Requisito-orfao-e-codigo-orfao.md -->

# Requisito órfão e código órfão

Dois lados do mesmo problema: elos quebrados na [[Cadeia de rastreabilidade|Rastreabilidade-Cadeia-de-rastreabilidade]].

## Requisito órfão

Um requisito registrado que nunca gerou história, ou cuja história nunca gerou commit. Geralmente significa: trabalho esquecido no backlog, ou trabalho feito informalmente sem passar pelo [[Fluxo agil|Agil-Fluxo-agil]].

## Código órfão

Código em produção sem nenhum requisito/história rastreável por trás. Costuma vir de duas origens: mudança feita fora do processo normal (via [[Review pós-merge|Dev-Review-pos-merge]] sem registro, ou hotfix sem retroagir a referência), ou funcionalidade cujo requisito original já não é mais relevante, mas o código nunca foi removido.

## O que fazer ao encontrar um

- Requisito órfão: descartar formalmente se não é mais relevante, ou retomar no fluxo normal se ainda é
- Código órfão: investigar se ainda está em uso (veja [[Observabilidade e logs|Dev-Observabilidade-e-logs]]); se não estiver, remover é melhor que manter — código sem dono nem propósito registrado é [[Gestão de dívida técnica|Dev-Gestao-de-divida-tecnica]] silenciosa

---

[[Voltar: Verificação e auditoria|Rastreabilidade-Verificacao-e-auditoria]] | [[Inicio|Home]]

<!-- END FILE -->

<!-- FILE: Rastreabilidade-Revisao-periodica-da-matriz.md -->

# Revisão periódica da matriz

Mesmo com o [[Checklist de rastreabilidade na DoD|Rastreabilidade-Checklist-de-rastreabilidade-na-DoD]] em uso, vale revisar a [[Matriz de rastreabilidade|Rastreabilidade-Matriz-de-rastreabilidade]] como um todo periodicamente — problemas sistêmicos só aparecem olhando o conjunto.

## O que verificar na revisão

- Requisitos sem história, história sem commit, commit sem teste — veja [[Requisito órfão e código órfão|Rastreabilidade-Requisito-orfao-e-codigo-orfao]]
- [[Feature toggles|Dev-Feature-toggles]] antigas ainda ativas sem justificativa clara
- Requisitos concluídos há muito tempo sem release associada — sinal de trabalho pronto mas nunca liberado

## Frequência sugerida

Trimestral costuma ser suficiente para times sem exigência formal de auditoria; mensal ou por release, para times sob [[Auditoria e conformidade|Rastreabilidade-Auditoria-e-conformidade]] mais rígida. Se a [[Geração de relatório de cobertura de requisito|Rastreabilidade-Geracao-de-relatorio-de-cobertura-de-requisito]] está automatizada, essa revisão fica muito mais rápida — é questão de rodar o relatório e olhar as exceções.

---

[[Voltar: Verificação e auditoria|Rastreabilidade-Verificacao-e-auditoria]] | [[Inicio|Home]]

<!-- END FILE -->
